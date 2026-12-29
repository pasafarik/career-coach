#!/usr/bin/env python3
"""Checks and packages the career coach.

Usage: python3 build.py --check          checks only (enough before proposing a change; needs Python 3 and Node.js)
       python3 build.py --no-video       checks + packages to try out in dist-test/ (not for the website)
       python3 build.py                  checks + the whole website in dist/ (maintainer only: needs the video and ffmpeg)

Checks (all must pass, otherwise nothing is packaged):
  1. no personal data: only the maintainer has the list of names, without it the check is skipped with a warning
  2. no dramatic slogans in Czech texts
  3. CLAUDE.md under 200 lines, every SKILL.md under 500, frontmatter with name + description
  4. links [text](file) and paths in `code` lead to files that exist
  5. markers used in the instructions are in the templates; no marker or `code` broken across lines
  6. instructions are in English: Czech letters only in languages/, countries/ and templates/cs/
  7. languages: every file in languages/<code>/ has its English twin and uses its headings; every language of the website has templates
  8. valid JSON, tests of the overview (node tests/test_overview.js)
  9. the version in build-config.json = coach/program/VERSION and is the newest one in every list of changes
 10. the lists of changes are for the user: 1 to 6 short points per version, no technical words, the same number of points in every language
"""
import argparse
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COACH = ROOT / "coach"
TEMPLATES = COACH / "program/templates"
DIST = ROOT / "dist"
CFG = json.loads((ROOT / "build-config.json").read_text(encoding="utf-8"))
TEXTS = json.loads((ROOT / "web/texts.json").read_text(encoding="utf-8"))
VERSION = CFG["version"]
BASE = CFG["web_url"].rstrip("/")
PRIVATE_WORDS = ROOT.parent / "skill" / "build-zakazane.txt"  # outside the project, only the maintainer has it
VIDEO = ROOT.parent / "uvod"  # the introductory video, outside the project too
PIECE = 1024 * 1024  # the video is on the website also cut into pieces, why: web/_worker.js
TEXT_FILES = {".md", ".py", ".json", ".html", ".txt", ".ics", ".js", ".yml", ""}
DRAMA = ["tvrdá práce", "žádná omáčka", "tvrdé požadavky", "čas vypršel", "volba je na tobě", "nebudu tě chválit", "odmakat"]
PERSONAL = re.compile(r"[\w.+-]+@(?!example\.)[\w-]+\.[a-z]{2,}|(?<!\d)(?:\+420 ?)?[1-9]\d{2} \d{3} \d{3}(?! ?\d)", re.I)  # e-mail, phone
CZECH = re.compile(r"[ěščřžůďťňĚŠČŘŽŮĎŤŇ]")
MARKER = re.compile(r"<!-- ?([A-Z]+-[A-Z-]+) ?-->")
RUNTIME = ("my/overview.html", "my/reminder.ics", "my/mapping/", "my/market/", "my/portfolio/", "my/website/", "my/projects/", "my/evidence/", "my/my-", "my/cv/",
           "my/online-presence.md", "my/linkedin.md", "my/interview.md", "my/jobs/")  # created only at the user's (Write to a new file); beginnings of paths

# words a beginner wouldn't understand in the list of changes (the coach reads it out to them when a new version comes)
TECHNICAL = re.compile(r"`|\*|_|https?:|\.(?:md|js|json|py|html|zip)\b|\b(?:skill(?:y|u|ů|em|ech)?|prompt(?:s|y|u|ů|em|ech)?|tokens?|token(?:y|u|ů)|hooks?|commits?|repo(?:s|sitor\w+|zitář\w*)?|github\w*|"
                       r"scripts?|skript\w*|templates?|šablon\w*|markers?|značk(?:y|ách|ami) v\b|manifest\w*|json|api|mcp|curl|(?:sub)?agent(?:s|i|a|y|ů|em|ech)?|bug\w*|refactor\w*|refaktor\w*|changelog\w*|"
                       r"branch\w*|deploy\w*|terminal\w*|terminál\w*|connectors?|konektor\w*|frontmatter|regex\w*|parser\w*)\b", re.I)

errors, warnings = [], []


def files():
    for p in sorted(COACH.rglob("*")):
        if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts:
            yield p


def rel(p):
    return p.relative_to(COACH if COACH in p.parents else ROOT).as_posix()


def text(p):
    return p.read_text(encoding="utf-8") if p.suffix in TEXT_FILES else ""


def nfc(t):
    return unicodedata.normalize("NFC", t)


def private_words():
    """A line = a word anywhere in the text; a line starting with "re:" = a regular expression."""
    if not PRIVATE_WORDS.exists():
        return []
    lines = [nfc(r.strip()) for r in PRIVATE_WORDS.read_text(encoding="utf-8").splitlines() if r.strip() and not r.startswith("#")]
    return [re.compile(r[3:].strip() if r.startswith("re:") else re.escape(r), re.I) for r in lines]


def check_words():
    words = private_words()
    if not words:
        warnings.append("the list of private words isn't here, the maintainer runs this check before a release")
    for p in [*files(), *(ROOT / "web").iterdir()]:
        lines = text(p).splitlines()
        for i, line in enumerate(lines, 1):
            for m in filter(None, (w.search(nfc(line)) for w in words)):
                errors.append(f"private word '{m[0]}': {rel(p)}:{i}")
            if PERSONAL.search(line):
                errors.append(f"looks like an e-mail or a phone number: {rel(p)}:{i}")
            around = " ".join(lines[max(0, i - 3):i]).lower()
            for d in DRAMA:
                if d in line.lower() and not re.search(r"zakáz|žádná hesla|bez hesel|nepoužív|no slogans|without slogans", around):
                    errors.append(f"dramatic slogan '{d}': {rel(p)}:{i}")


def check_lengths():
    n = len(text(COACH / "CLAUDE.md").splitlines())
    if n >= 200:
        errors.append(f"CLAUDE.md has {n} lines (limit 200)")
    skills = sorted((COACH / ".claude/skills").glob("*/SKILL.md"))
    if {s.parent.name for s in skills} != {"start", "career", "ai-path", "explain"}:
        errors.append(f"skills: {[s.parent.name for s in skills]}, expected start, career, ai-path, explain")
    for s in skills:
        t = text(s)
        if len(t.splitlines()) >= 500:
            errors.append(f"{rel(s)} has {len(t.splitlines())} lines (limit 500)")
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if not m or f"name: {s.parent.name}\n" not in m[1] + "\n" or "description:" not in m[1]:
            errors.append(f"{rel(s)}: frontmatter needs name: {s.parent.name} and description")
        elif len(re.search(r"description: (.*)", m[1])[1]) > 1024:
            errors.append(f"{rel(s)}: description is over 1024 characters")
    for a in sorted((COACH / ".claude/agents").glob("*.md")):
        if not re.match(rf"---\nname: {a.stem}\ndescription: ", text(a)):
            errors.append(f"{rel(a)}: frontmatter needs name: {a.stem} and description")


def check_links():
    for p in files():
        if p.suffix != ".md":
            continue
        t = text(p)
        for target in re.findall(r"\]\(([^)#\s]+)[^)]*\)", t):
            if not target.startswith(("http://", "https://", "mailto:")) and not (p.parent / target).exists():
                errors.append(f"link leads nowhere: {rel(p)} → {target}")
        for path in re.findall(r"`((?:program|\.claude|languages|countries)/[^`\s*…]+)`", t):
            path = path.replace("<lang>", "en").rstrip("/.,;:")
            if "<" not in path and not (COACH / path).exists() and not path.startswith(("program/new-", ".claude/settings.local.json", ".claude/skills/my-")):
                errors.append(f"path doesn't exist: {rel(p)} → {path}")


def check_markers():
    """Every marker mentioned in the instructions is in a template or in a pattern of a file that a skill creates (alone on a line); every my/ file has a template."""
    for lang in templates():
        all_text = "\n".join(text(s) for s in (TEMPLATES / lang).rglob("*") if s.is_file())
        all_text += "\n" + "\n".join(r.strip() for s in files() if s.suffix == ".md" for r in text(s).splitlines() if MARKER.fullmatch(r.strip()))
        for p in files():
            if p.suffix != ".md" or "templates" in p.parts:
                continue
            t = text(p)
            errors.extend(f"marker {z} isn't in templates/{lang}: {rel(p)}" for z in set(MARKER.findall(t)) if f"<!-- {z} -->" not in all_text)
            errors.extend(f"marker /*{z}*/ isn't in templates/{lang}: {rel(p)}" for z in set(re.findall(r"/\*([A-Z-]+)\*/", t)) if f"/*{z}*/" not in all_text)
            for path in set(re.findall(r"`(my/[^`\s*<…]+)`", t)):
                path = path.rstrip(".,;:")
                if not path.startswith(RUNTIME) and "YYYY" not in path and path != "my/" and not (TEMPLATES / lang / path).exists():
                    errors.append(f"{path} has no template in templates/{lang}: {rel(p)}")
    for p in files():
        if p.suffix == ".md":
            for i, line in enumerate(text(p).splitlines(), 1):
                if line.count("<!--") != line.count("-->"):
                    errors.append(f"broken marker: {rel(p)}:{i}")
                if line.replace("```", "").count("`") % 2:
                    errors.append(f"`code` broken across lines: {rel(p)}:{i}")


def templates():
    return sorted(d.name for d in TEMPLATES.iterdir() if d.is_dir())


def check_languages():
    for p in files():
        r = rel(p)
        if p.suffix == ".md" and not r.startswith(("languages/", "countries/", "program/templates/")):
            errors.extend(f"Czech letters in the English instructions: {r}:{i}" for i, line in enumerate(text(p).splitlines(), 1) if CZECH.search(line))
        if r.startswith("languages/") and r.count("/") > 1:
            _, lang, rest = r.split("/", 2)
            twin = COACH / ".claude/skills" / rest
            if not twin.exists():
                errors.append(f"{r}: there is no .claude/skills/{rest}")
                continue
            head = lambda t, n: {h.strip() for h in re.findall(rf"(?m)^#{{{n},}}\s+(.+)$", t)}
            missing = head(text(p), 2) - head(text(twin), 1)
            errors.extend(f"{r}: the English file has no heading '{h}'" for h in sorted(missing))
    for lang in TEXTS:
        if lang not in templates() or not (COACH / f"languages/{lang}.md").exists():
            errors.append(f"language {lang}: templates/{lang}/ or languages/{lang}.md is missing")
        for k in ("install", "page"):
            if set(TEXTS[lang][k]) != set(TEXTS["en"][k]):
                errors.append(f"web/texts.json: {lang}.{k} has other keys than en")


def check_json_and_tests():
    for p in [*files(), ROOT / "web/_routes.json"]:
        if p.suffix == ".json":
            try:
                json.loads(text(p))
            except ValueError as e:
                errors.append(f"invalid JSON {rel(p)}: {e}")
    if not shutil.which("node"):
        errors.append("node is missing (tests of the overview run in Node.js)")
        return
    r = subprocess.run(["node", str(ROOT / "tests/test_overview.js")], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        errors.append("tests of the overview failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])


def check_version():
    v = text(COACH / "program/VERSION").strip()
    if v != VERSION:
        errors.append(f"program/VERSION is {v}, build-config.json {VERSION}")


def check_changes():
    """The coach compares the first heading with program/VERSION and reads the points out to the user (coach/program/update.md)."""
    lists = {p: text(p) for p in [COACH / "program/CHANGELOG.md", *sorted((ROOT / "web").glob("CHANGELOG.*.md"))]}
    for lang in TEXTS:
        if lang != "en" and ROOT / f"web/CHANGELOG.{lang}.md" not in lists:
            errors.append(f"web/CHANGELOG.{lang}.md is missing")
    counts = {}
    for p, t in lists.items():
        parts = re.split(r"(?m)^## ", t)[1:]
        numbers = [re.match(r"(\d+\.\d+\.\d+) \(.+\)\n", x) for x in parts]
        if not all(numbers):
            errors.append(f"{rel(p)}: every heading must look like '## 1.2.3 (December 2026)'")
            continue
        order = [tuple(map(int, n[1].split("."))) for n in numbers]
        if order != sorted(set(order), reverse=True) or numbers[0][1] != VERSION:
            errors.append(f"{rel(p)}: the newest version ({VERSION}) must be first, the older ones below it")
        for n, part in zip(numbers, parts):
            lines = [r for r in part.splitlines()[1:] if r.strip()]
            counts.setdefault(n[1], {})[rel(p)] = len(lines)
            if not 1 <= len(lines) <= 6:
                errors.append(f"{rel(p)} {n[1]}: {len(lines)} points, 1 to 6 are allowed")
            for r in lines:
                bad = TECHNICAL.search(r[2:])
                if not r.startswith("- ") or len(r) > 122 or bad:
                    errors.append(f"{rel(p)} {n[1]}: " + (f"technical word '{bad[0]}'" if bad else "every line is one point '- …', at most 120 characters") + f": {r[:60]}…")
    errors.extend(f"list of changes {v}: the languages differ {c}" for v, c in counts.items() if len(c) != len(lists) or len(set(c.values())) != 1)


def package(lang, out):
    """One zip per language: the same program, only the language, the address and the setting of the language of answers differ."""
    c = TEXTS[lang]
    base = BASE + ("/" + c["path"] if c["path"] else "")
    settings = json.loads(text(COACH / ".claude/settings.json"))
    # the look for a new version at every start (program/update.md) must not open a permission window
    settings["permissions"]["allow"] += [f"{tool} -fsSL -m 10 -o program/new-changelog.md {base}/news.md)" for tool in ("Bash(curl", "PowerShell(curl.exe")]
    own = ROOT / f"web/CHANGELOG.{lang}.md"
    changed = {"program/CHANGELOG.md": text(own if own.exists() else COACH / "program/CHANGELOG.md"), "program/LANGUAGE": lang + "\n", "program/SOURCE": base + "\n", ".claude/settings.json": json.dumps({**({"language": c["claude_language"]} if c["claude_language"] else {}), **settings}, ensure_ascii=False, indent=2) + "\n"}
    names = sorted({rel(p) for p in files()} | set(changed) | {"program/MANIFEST"})
    changed["program/MANIFEST"] = "\n".join(names) + "\n"
    target = out / f"coach-{VERSION}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            z.writestr(n, changed[n].encode("utf-8") if n in changed else (COACH / n).read_bytes())
    shutil.copyfile(target, out / "coach.zip")
    print(f"package {lang}: {target.relative_to(ROOT)} ({target.stat().st_size // 1024} KiB, {len(names)} files)")
    return base


def fill(t, values):
    for k, v in values.items():
        t = t.replace("{" + k + "}", v)
    return t


def website(lang, out, base, video):
    c = TEXTS[lang]
    p = c["page"]
    sentence = c["sentence"].replace("{BASE_URL}", base)
    lines = {k: v.replace("{VERSION}", VERSION) for k, v in c["install"].items()}
    install = fill(text(ROOT / "web/install.template.md"), {**lines, "SENTENCE": sentence, "VERSION": VERSION, "LANG": lang, "FOLDER": c["folder"], "BASE_URL": base})
    items = lambda x, n: "".join(" " * n + f"<li>{i}</li>\n" for i in x)
    others = "".join(f' · <a href="/{TEXTS[o]["path"]}{"/" if TEXTS[o]["path"] else ""}">{TEXTS[o]["page"]["subtitles"]}</a>' for o in TEXTS if o != lang)
    film = ('  <div class="wide video">\n    <video controls preload="metadata" poster="uvod.jpg" playsinline>\n      <source src="uvod.mp4" type="video/mp4">\n'
            f'      <track kind="subtitles" srclang="{lang}" label="{p["subtitles"]}" src="uvod.cs.vtt" default>\n    </video>\n  </div>\n') if video else ""
    stage = CFG["stage"]  # "Beta" next to the name; an empty text = no label
    page = fill(text(ROOT / "web/page.template.html"), {
        "BADGE": f' <span class="beta">{stage}</span>' if stage else "", "STAGE": f" {stage}. {p['stageText']}" if stage else "",
        "VIDEO": film, "STEPS": items(p["steps"], 8), "WHAT": items(p["whatItems"], 10), "SENTENCE": html.escape(sentence), "OTHER_LANGUAGES": others, "LANG": lang, "VERSION": VERSION,
        "COPIED_JS": json.dumps(p["copied"], ensure_ascii=False), "SELECT_JS": json.dumps(p["select"], ensure_ascii=False), **{k: v for k, v in p.items() if isinstance(v, str)}})
    for name, t in (("install.md", install), ("index.html", page)):
        left = re.findall(r"\{[A-Za-z_]+\}", re.sub(r"(?s)<style>.*?</style>|<script>.*?</script>", "", t))
        if left:
            sys.exit(f"ERROR: {lang}/{name} has unfilled places: {left}")
        (out / name).write_text(t, encoding="utf-8")
    (out / "sentence.txt").write_text(sentence + "\n", encoding="utf-8")
    own = ROOT / f"web/CHANGELOG.{lang}.md"  # what's new in the language of the page; without it the English one
    shutil.copyfile(own if own.exists() else COACH / "program/CHANGELOG.md", out / "CHANGELOG.md")
    (out / "version.json").write_text(json.dumps({"version": VERSION, "zip": f"coach-{VERSION}.zip"}) + "\n", encoding="utf-8")


def add_video():
    v = CFG["video"]
    shutil.copyfile(VIDEO / f"uvod-{v}.mp4", DIST / "uvod.mp4")
    shutil.copyfile(VIDEO / f"uvod-{v}.cs.vtt", DIST / "uvod.cs.vtt")
    if re.search(r"\bměsíc", text_of(DIST / "uvod.cs.vtt")):
        sys.exit("ERROR: the subtitles say how long the program takes (never say it)")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.6", "-i", str(DIST / "uvod.mp4"), "-frames:v", "1", "-q:v", "3", str(DIST / "uvod.jpg")], check=True)
    if (DIST / "uvod.mp4").stat().st_size > 25 * 1024 * 1024:
        sys.exit("ERROR: uvod.mp4 is over 25 MiB (Cloudflare limit per file)")
    # the video in parts (HTTP Range): without it seeking doesn't work in Chrome
    data = (DIST / "uvod.mp4").read_bytes()
    (DIST / "video").mkdir()
    for i in range(0, len(data), PIECE):
        (DIST / f"video/{i // PIECE}.bin").write_bytes(data[i:i + PIECE])
    worker = text(ROOT / "web/_worker.js")
    for place, value in (("0/*VIDEO_LENGTH*/", len(data)), ("0/*PIECE_LENGTH*/", PIECE), ("0/*VIDEO_HASH*/", hashlib.sha256(data).hexdigest()[:32])):
        if worker.count(place) != 1:
            sys.exit(f"ERROR: web/_worker.js has no place {place}")
        worker = worker.replace(place, str(value))
    (DIST / "_worker.js").write_text(worker, encoding="utf-8")
    shutil.copyfile(ROOT / "web/_routes.json", DIST / "_routes.json")


def text_of(p):
    return p.read_text(encoding="utf-8")


def check_dist(video):
    """What goes on the website: only the listed files and no private word in any text. Anything extra = stop."""
    per_lang = {"index.html", "install.md", "sentence.txt", "CHANGELOG.md", "version.json", "coach.zip", f"coach-{VERSION}.zip"}
    allowed = {"_headers", "_redirects"} | {f"{c['path'] + '/' if c['path'] else ''}{f}" for c in TEXTS.values() for f in per_lang}
    if video:
        allowed |= {"uvod.mp4", "uvod.cs.vtt", "uvod.jpg", "_worker.js", "_routes.json"} | {f"video/{i}.bin" for i in range(-(-(DIST / "uvod.mp4").stat().st_size // PIECE))}
    there = {p.relative_to(DIST).as_posix() for p in DIST.rglob("*") if p.is_file() and p.name != ".DS_Store"}
    if there != allowed:
        sys.exit(f"ERROR: dist differs from the list: extra {sorted(there - allowed)}, missing {sorted(allowed - there)}")
    for p in DIST.rglob("*"):
        if p.is_file() and p.suffix not in {".zip", ".mp4", ".jpg", ".bin"} and p.name != ".DS_Store":
            t = nfc(text_of(p)).replace(CFG["github"], "")  # the address of the project itself, only in _redirects
            for w in private_words():
                if w.search(t):
                    sys.exit(f"ERROR: private word '{w.search(t)[0]}' in dist/{p.relative_to(DIST)}")


def main():
    global DIST
    sys.stdout.reconfigure(encoding="utf-8")  # Windows
    a = argparse.ArgumentParser()
    a.add_argument("--check", action="store_true")
    a.add_argument("--no-video", action="store_true")
    args = a.parse_args()
    for check in (check_words, check_lengths, check_links, check_markers, check_languages, check_json_and_tests, check_version, check_changes):
        check()
    for w in warnings:
        print("WARNING: " + w)
    if errors:
        print(f"ERRORS ({len(errors)}):\n" + "\n".join("  - " + e for e in errors))
        sys.exit(1)
    print("checks: all passed")
    if args.check:
        return
    video = not args.no_video
    if not video:
        DIST = ROOT / "dist-test"
    elif not PRIVATE_WORDS.exists() or not (VIDEO / f"uvod-{CFG['video']}.mp4").exists():
        sys.exit("ERROR: only the maintainer builds the whole website (the list of private words or the video is missing). To try it out: python3 build.py --no-video")
    else:  # only what went through git goes on the website: nothing half-done, trial or hidden in .gitignore
        extra = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-o", "coach"], capture_output=True, text=True, check=True).stdout
        extra = [r for r in extra.splitlines() if not r.endswith(".DS_Store")]
        if extra:
            sys.exit(f"ERROR: there are files in coach/ that git doesn't know: {extra}")
    shutil.rmtree(DIST, ignore_errors=True)
    for lang, c in TEXTS.items():
        out = DIST / c["path"]
        out.mkdir(parents=True, exist_ok=True)
        website(lang, out, package(lang, out), video and c["video"])
    # the website isn't indexed: a header for all files, no robots.txt on purpose (Google: noindex works only when robots.txt doesn't block the page)
    (DIST / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n", encoding="utf-8")
    # /news.md = the newest list of changes on GitHub; the coach looks at it at every start (coach/program/update.md)
    news = "".join(f"/{c['path'] + '/' if c['path'] else ''}news.md {CFG['github']}/{'coach/program/CHANGELOG.md' if lang == 'en' else f'web/CHANGELOG.{lang}.md'} 302\n" for lang, c in TEXTS.items())
    # addresses of version 0.2.0 (its sentence and its version check); without this Cloudflare answers them with the home page and status 200
    (DIST / "_redirects").write_text("/instalace.md /install.md 302\n/verze.json /version.json 302\n/ZMENY.md /CHANGELOG.md 302\n" + news, encoding="utf-8")
    if video:
        add_video()
    check_dist(video)


if __name__ == "__main__":
    main()
