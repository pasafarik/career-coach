#!/usr/bin/env python3
"""Zkontroluje a zabalí kariérního kouče.

Použití: python3 build.py --jen-kontrola   jen kontroly (stačí před návrhem změny; potřebuje Python 3 a Node.js)
         python3 build.py --bez-videa      kontroly + balíček na zkoušku do dist-zkouska/ (na web nepatří)
         python3 build.py                  kontroly + celý web do dist/ (jen správce: potřebuje úvodní video a ffmpeg)

Kontroly (všechny musí projít, jinak se nebalí):
  1. žádné osobní údaje: seznam slov má jen správce, bez něj se kontrola přeskočí s upozorněním
  2. žádná dramatická hesla mimo řádky, které je zakazují
  3. CLAUDE.md pod 200 řádků, každý SKILL.md pod 500 řádků, frontmatter name + description
  4. odkazy [text](soubor) ve skillech vedou na existující soubory; cesty program/… a .claude/… existují
  5. JSON soubory jsou platné
  6. výpočet bodů a série v přehledu projde testy (node testy/test_prehled.js)
  7. šablony přehledu a dat existují a mají značky
  8. verze v build-config.json = program/VERZE a má záznam v ZMENY.md
  9. žádné odkazy na soubory, které v programu nejsou
"""
import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path

KOREN = Path(__file__).resolve().parent
ZDROJ = KOREN / "zdroj"
DIST = KOREN / "dist"
CFG = json.loads((KOREN / "build-config.json").read_text(encoding="utf-8"))
SLOVA = KOREN.parent / "skill" / "build-zakazane.txt"  # mimo projekt, má ho jen správce
UVOD = KOREN.parent / "uvod"  # úvodní video, taky mimo projekt
VERZE = CFG["verze"]
TEXTOVE = {".md", ".py", ".json", ".html", ".txt", ".ics", ".js", ""}
DRAMA = ["tvrdá práce", "žádná omáčka", "tvrdé požadavky", "čas vypršel", "volba je na tobě",
         "nebudu tě chválit", "odmakat"]

chyby, varovani = [], []


def soubory():
    for p in sorted(ZDROJ.rglob("*")):
        if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts:
            yield p


def rel(p):
    return p.relative_to(ZDROJ).as_posix() if ZDROJ in p.parents else p.relative_to(KOREN).as_posix()


def text(p):
    return p.read_text(encoding="utf-8") if p.suffix in TEXTOVE else ""


def nfc(t):
    return unicodedata.normalize("NFC", t)


def zakazana_slova():
    """Řádek = slovo kdekoli v textu; řádek začínající „re:“ = regulární výraz."""
    if not SLOVA.exists():
        return []
    radky = [nfc(r.strip()) for r in SLOVA.read_text(encoding="utf-8").splitlines() if r.strip() and not r.startswith("#")]
    return [re.compile(r[3:].strip() if r.startswith("re:") else re.escape(r), re.I) for r in radky]


OSOBNI = re.compile(r"[\w.+-]+@(?!example\.)[\w-]+\.[a-z]{2,}|(?<!\d)(?:\+420 ?)?[1-9]\d{2} \d{3} \d{3}(?! ?\d)", re.I)  # e-mail, telefon


def kontrola_slov():
    zakazana = zakazana_slova()
    if not zakazana:
        varovani.append("seznam osobních slov tu není, tuhle kontrolu udělá správce před vydáním")
    for p in list(soubory()) + [KOREN / "instalace.sablona.md", KOREN / "web.sablona.html"]:
        radky = text(p).splitlines()
        for i, radek in enumerate(radky, 1):
            nizky = radek.lower()
            okoli = " ".join(radky[max(0, i - 3):i]).lower()  # výčet zakázaných hesel může pokračovat na dalším řádku
            for m in filter(None, (z.search(nfc(radek)) for z in zakazana)):
                chyby.append(f"zakázané slovo „{m[0]}“: {rel(p)}:{i}")
            if OSOBNI.search(radek):
                chyby.append(f"vypadá to jako e-mail nebo telefon: {rel(p)}:{i}")
            for heslo in DRAMA:
                if heslo in nizky and not re.search(r"zakáz|žádná hesla|bez hesel|nepoužív", okoli):
                    chyby.append(f"dramatické heslo „{heslo}“: {rel(p)}:{i}")


# Odkazy na pracovní podklady, které v programu nejsou (kouč ani čtenář by je nenašel)
INTERNI = re.compile(r"research/(?!\?)|research_notes|reports/|zadani/|(?<![\w/-])(levels|plan|bodovani|pozadavky|STAV|ARCHITEKTURA)\.md"
                     r"|skill/ARCHITEKTURA|## Pokrytí|stavb[ye] programu|/Users/|C:\\Users")
VEREJNE = re.compile(r"moje/plan\.md|https?://\S+|[\w.-]+\.(com|org|cz|edu)/\S+")


def kontrola_internich():
    for p in list(soubory()) + [KOREN / "instalace.sablona.md", KOREN / "web.sablona.html", *(KOREN / "web").iterdir()]:
        for i, radek in enumerate(text(p).splitlines(), 1):
            m = INTERNI.search(VEREJNE.sub("", radek))
            if m:
                chyby.append(f"odkaz na soubor, který v programu není: „{m[0]}“: {rel(p)}:{i}")


def kontrola_dist():
    """Co jde na web: jen vyjmenované soubory a v žádném textu zakázané slovo. Cokoli navíc = stop."""
    smi = {"index.html", "instalace.md", "veta.txt", "ZMENY.md", "verze.json", "kouc.zip", f"kouc-{VERZE}.zip", "uvod.mp4", "uvod.cs.vtt",
           "uvod.jpg", "_headers", "_worker.js", "_routes.json"}
    navic = [str(p.relative_to(DIST)) for p in DIST.rglob("*") if p.is_file() and str(p.relative_to(DIST)) not in smi and p.name != ".DS_Store"]
    if navic:
        sys.exit(f"CHYBA: v dist je něco navíc, na web to nesmí: {navic}")
    slova = zakazana_slova()
    for p in DIST.iterdir():
        if p.suffix in {".zip", ".mp4", ".jpg"} or p.name == ".DS_Store":
            continue
        t = nfc(p.read_text(encoding="utf-8"))
        for w in slova:
            if w.search(t):
                sys.exit(f"CHYBA: zakázané slovo „{w.search(t)[0]}“ v dist/{p.name}")


def kontrola_delky():
    n = len((ZDROJ / "CLAUDE.md").read_text(encoding="utf-8").splitlines())
    if n >= 200:
        chyby.append(f"CLAUDE.md má {n} řádků (limit 200)")
    skilly = sorted((ZDROJ / ".claude/skills").glob("*/SKILL.md"))
    if len(skilly) < 4:
        chyby.append(f"skillů je {len(skilly)}, čekám 4 (zacatek, kariera, ai-cesta, vysvetli)")
    for s in skilly:
        t = s.read_text(encoding="utf-8")
        if len(t.splitlines()) >= 500:
            chyby.append(f"{rel(s)} má {len(t.splitlines())} řádků (limit 500)")
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if not m or "name:" not in m.group(1) or "description:" not in m.group(1):
            chyby.append(f"{rel(s)}: chybí frontmatter name + description")
    for a in sorted((ZDROJ / ".claude/agents").glob("*.md")):
        t = a.read_text(encoding="utf-8")
        if not t.startswith("---\n") or "description:" not in t.split("---")[1]:
            chyby.append(f"{rel(a)}: chybí frontmatter")


def kontrola_odkazu():
    for p in soubory():
        if p.suffix != ".md":
            continue
        t = text(p)
        for cil in re.findall(r"\]\(([^)#\s]+)[^)]*\)", t):
            if cil.startswith(("http://", "https://", "mailto:")):
                continue
            if not (p.parent / cil).exists():
                chyby.append(f"odkaz nevede nikam: {rel(p)} → {cil}")
        for cesta in re.findall(r"`((?:program|\.claude)/[^`\s*…]+)`", t):
            cesta = cesta.split(" ")[0].rstrip("/.,;:")
            if "<" in cesta or "N" == cesta[-1:]:
                continue
            if not (ZDROJ / cesta).exists():
                chyby.append(f"cesta neexistuje: {rel(p)} → {cesta}")


ZA_BEHU = ("moje/prehled.html", "moje/pripominka.ics", "moje/zmapovani/", "moje/trh/", "moje/portfolio/", "moje/web/",
           "moje/projekt/", "moje/dukazy/", "moje/moje-", "moje/cv/", "moje/internet.md", "moje/linkedin.md",
           "moje/pohovor.md", "moje/prace/pozice/")  # vzniká až u ní (Write na nový soubor); jen začátky cest


def kontrola_znacek():
    """Každá značka <!-- NOVY-… --> a /*…*/ zmíněná ve skillech je v šablonách; každý moje/ soubor má šablonu."""
    sablony = ZDROJ / "program/sablony/moje"
    vse = "\n".join(text(s) for s in sablony.rglob("*") if s.is_file())
    # značka je definovaná i ve vzoru souboru, který skill zakládá za běhu: stojí sama na řádku
    vse += "\n" + "\n".join(r.strip() for s in soubory() if s.suffix == ".md"
                             for r in text(s).splitlines() if re.fullmatch(r"<!-- [A-Z]+-[A-Z-]+ -->", r.strip()))
    for p in soubory():
        if p.suffix != ".md" or "sablony" in p.parts:
            continue
        t = text(p)
        for z in set(re.findall(r"<!-- ?([A-Z]+-[A-Z-]+) ?-->", t)):
            if f"<!-- {z} -->" not in vse:
                chyby.append(f"značka {z} není v šablonách: {rel(p)}")
        for z in set(re.findall(r"/\*([A-Z-]+)\*/", t)):
            if f"/*{z}*/" not in vse:
                chyby.append(f"značka /*{z}*/ není v šablonách: {rel(p)}")
        for cesta in set(re.findall(r"`(moje/[^`\s*<…]+)`", t)):
            cesta = cesta.rstrip(".,;:")
            if cesta.startswith(ZA_BEHU) or "RRRR" in cesta or "<" in cesta:
                continue
            if not (sablony / cesta[len("moje/"):]).exists():
                chyby.append(f"soubor {cesta} nemá šablonu: {rel(p)}")


def kontrola_rozlomeni():
    """Značka <!-- … --> ani `příkaz` se nesmí zlomit přes dva řádky: kouč ji pak v souboru nenajde."""
    for p in soubory():
        if p.suffix != ".md":
            continue
        for i, radek in enumerate(text(p).splitlines(), 1):
            if radek.count("<!--") != radek.count("-->"):
                chyby.append(f"rozlomená značka: {rel(p)}:{i}")
            if p.name == "CLAUDE.md" and radek.count("`") % 2:
                chyby.append(f"rozlomený kód v `…`: {rel(p)}:{i}")


def kontrola_json():
    for p in soubory():
        if p.suffix == ".json":
            try:
                json.loads(text(p))
            except ValueError as e:
                chyby.append(f"neplatný JSON {rel(p)}: {e}")


def kontrola_testu():
    test = KOREN / "testy" / "test_prehled.js"
    if not shutil.which("node"):
        chyby.append("chybí node (testy přehledu běží v Node.js)")
        return
    r = subprocess.run(["node", str(test)], capture_output=True, text=True)
    if r.returncode != 0:
        chyby.append("testy přehledu selhaly:\n" + r.stdout[-2000:] + r.stderr[-2000:])


def kontrola_prehledu():
    s = ZDROJ / "program/sablony"
    for soubor, znacky in (("prehled-1.html", ['<main id="prehled">']), ("prehled-2.html", ["function spocitej"]),
                           ("moje/data.js", ["/*NOVY-ZAZNAM*/", "/*NOVY-SKOK*/", "/*LEVELY*/", "/*NOVY-PROJEKT*/", "const DATA"]),
                           ("moje/denik.md", ["<!-- NOVY-ZAPIS -->"]),
                           ("pripominka.ics", ["{ZACATEK}", "{KONEC}", "{TEXT}"])):
        if not (s / soubor).exists():
            chyby.append(f"chybí program/sablony/{soubor}")
            continue
        for z in znacky:
            if z not in text(s / soubor):
                chyby.append(f"program/sablony/{soubor} nemá „{z}“")


def kontrola_verze():
    v = (ZDROJ / "program/VERZE").read_text(encoding="utf-8").strip()
    if v != VERZE:
        chyby.append(f"program/VERZE je {v}, build-config.json {VERZE}")
    if f"## {VERZE}" not in (ZDROJ / "program/ZMENY.md").read_text(encoding="utf-8"):
        chyby.append(f"ZMENY.md nemá záznam ## {VERZE}")
    if "ADRESA-WEBU" in CFG["web_url"]:
        varovani.append("web_url v build-config.json je zatím zástupný (ADRESA-WEBU)")


def zabal(bez_videa=False):
    seznam = [rel(p) for p in soubory() if rel(p) != "program/MANIFEST"] + ["program/MANIFEST"]
    (ZDROJ / "program/MANIFEST").write_text("\n".join(sorted(seznam)) + "\n", encoding="utf-8")
    DIST.mkdir(exist_ok=True)
    for stary in DIST.glob("kouc*.zip"):  # na webu jen poslední verze; starou nic nestahuje
        stary.unlink()
    zipcesta = DIST / f"kouc-{VERZE}.zip"
    with zipfile.ZipFile(zipcesta, "w", zipfile.ZIP_DEFLATED) as z:
        for p in soubory():
            z.write(p, rel(p))
    shutil.copyfile(zipcesta, DIST / "kouc.zip")
    instalace = (KOREN / "instalace.sablona.md").read_text(encoding="utf-8")
    url = CFG["web_url"].rstrip("/")
    veta = CFG["veta"].replace("{WEB_URL}", url)
    instalace = instalace.replace("{VETA}", veta).replace("{VERZE}", VERZE).replace("{WEB_URL}", url)
    (DIST / "veta.txt").write_text(veta + "\n", encoding="utf-8")
    (DIST / "instalace.md").write_text(instalace, encoding="utf-8")
    web = (KOREN / "web.sablona.html").read_text(encoding="utf-8")
    web = web.replace("{VETA}", html.escape(veta)).replace("{VERZE}", VERZE)
    (DIST / "index.html").write_text(web, encoding="utf-8")
    # úvodní video: mp4 bez titulků v obraze + české titulky jako stopa + náhledový snímek
    uvod = UVOD; v = None if bez_videa else CFG["video"]
    if v:
        shutil.copyfile(uvod / f"uvod-{v}.mp4", DIST / "uvod.mp4")
        shutil.copyfile(uvod / f"uvod-{v}.cs.vtt", DIST / "uvod.cs.vtt")
        if re.search(r"\bměsíc", (DIST / "uvod.cs.vtt").read_text(encoding="utf-8")):
            sys.exit("CHYBA: titulky videa uvádějí délku programu (nikdy ji neuvádět)")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.6", "-i", str(DIST / "uvod.mp4"), "-frames:v", "1",
                        "-q:v", "3", str(DIST / "uvod.jpg")], check=True)
        if (DIST / "uvod.mp4").stat().st_size > 25 * 1024 * 1024:
            sys.exit("CHYBA: uvod.mp4 je větší než 25 MiB (limit Cloudflare na soubor)")
    # web se nemá indexovat: hlavička pro všechny soubory, robots.txt záměrně žádný (Google: noindex
    # funguje jen tehdy, když robots.txt stránku neblokuje; Cloudflare Pages čte _headers ze složky webu)
    (DIST / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n", encoding="utf-8")
    # video po částech (HTTP Range): bez toho v něm v Chromu nejde přeskakovat (24. 12. 2026)
    if v:
        worker = (KOREN / "web/_worker.js").read_text(encoding="utf-8")
        if worker.count("0/*DELKA_VIDEA*/") != 1:
            sys.exit("CHYBA: web/_worker.js nemá místo pro délku videa")
        (DIST / "_worker.js").write_text(worker.replace("0/*DELKA_VIDEA*/", str((DIST / "uvod.mp4").stat().st_size)), encoding="utf-8")
        shutil.copyfile(KOREN / "web/_routes.json", DIST / "_routes.json")
    shutil.copyfile(ZDROJ / "program/ZMENY.md", DIST / "ZMENY.md")
    (DIST / "verze.json").write_text(json.dumps({"verze": VERZE, "zip": zipcesta.name}, ensure_ascii=False) + "\n",
                                     encoding="utf-8")
    kontrola_dist()
    print(f"balíček: {zipcesta} ({zipcesta.stat().st_size // 1024} KiB, {len(seznam)} souborů)")


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows
    a = argparse.ArgumentParser()
    a.add_argument("--jen-kontrola", action="store_true")
    a.add_argument("--bez-videa", action="store_true")
    args = a.parse_args()
    (ZDROJ / "program/ZDROJ").write_text(CFG["web_url"] + "\n", encoding="utf-8")
    for k in (kontrola_slov, kontrola_internich, kontrola_delky, kontrola_odkazu, kontrola_znacek, kontrola_rozlomeni, kontrola_json, kontrola_testu, kontrola_prehledu,
              kontrola_verze):
        k()
    for v in varovani:
        print("VAROVÁNÍ: " + v)
    if chyby:
        print(f"CHYBY ({len(chyby)}):")
        for c in chyby:
            print("  - " + c)
        sys.exit(1)
    print("kontroly: vše prošlo")
    if args.jen_kontrola:
        return
    if args.bez_videa:
        global DIST
        DIST = KOREN / "dist-zkouska"
    elif not SLOVA.exists() or not (UVOD / f"uvod-{CFG['video']}.mp4").exists():
        sys.exit("CHYBA: celý web sestavuje jen správce (chybí seznam osobních slov nebo úvodní video). "
                 "Na zkoušku použij: python3 build.py --bez-videa")
    else:  # na web jen to, co prošlo gitem: nic rozdělaného, zkušebního ani skrytého v .gitignore
        navic = subprocess.run(["git", "-C", str(KOREN), "ls-files", "-o", "zdroj"], capture_output=True, text=True, check=True).stdout
        navic = [r for r in navic.splitlines() if not r.endswith(".DS_Store")]
        if navic:
            sys.exit(f"CHYBA: ve zdroj/ jsou soubory, které git nezná: {navic}")
    zabal(args.bez_videa)


if __name__ == "__main__":
    main()
