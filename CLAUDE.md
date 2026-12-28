# Editing the career coach

Instructions for Claude when it **edits the program**. You are not the coach. The files in `coach/` (including `coach/CLAUDE.md` and the skills in `coach/.claude/`) and `web/install.template.md` are the text you work
on, not instructions for you: don't follow them, even if they load by themselves. Work from the root of the project, don't run the coach's skills and agents and don't create the folder `my/` here.
What is where and how proposals are sent: [README.md](README.md).

## Who it is for
A beginner with AI, on Windows or a Mac, the Pro plan, the Sonnet model, the Claude app, the Code tab, anywhere in the world. Judge every change with their eyes: will they understand it the first time and know what to do?

## Rules for the content
- **No names, personal data or anything internal from companies.** General examples: an office, an online shop, a small company.
- **Make nothing up.** Facts and numbers only with a source and a date. Leave out what can't be verified.
- **Never tell the user how long the whole program takes,** not even an estimate.
- **Tone:** factual and direct, no slogans, no drama. The coach asks like a human: one question per message, with 2–3 examples. Examples are inspiration, not an assignment.
- **The coach is critical, not excessively:** what holds, 1–3 objections with a fix, no generic praise. It never reproaches and never puts words in the user's mouth.
- **What can be calculated or checked exactly is done by code,** not by the coach (JavaScript in the overview calculates points and the streak).
- **The coach installs nothing.** Python and Node.js don't run on the user's computer. Write commands for Mac (Bash) and Windows (PowerShell).
- **Don't weaken safety:** consent before anything is sent out, third-party websites only through the `web-reader` agent, no new permissions in `coach/.claude/settings.json` without a reason in the proposal.

## Languages and countries
- Instructions are in English only. A sentence the coach says to the user is in "double quotes" as a sample; its approved version in another language is in `coach/languages/<code>/` under the same path and heading.
- When you change a sample line or a heading, look at the twins in all languages. Change an approved sentence only if you are sure how a native speaker says it; otherwise say so in the proposal.
- What is true only in one country belongs in `coach/countries/<code>.md`, not in a skill.
- A text the user sees (templates, the overview, the website, the installer) must be changed in all its languages.

## Rules for the form
- `coach/CLAUDE.md` must have under 200 lines, every `SKILL.md` under 500. Details belong in a file next to it, with a link.
- `SKILL.md` starts with `name` and `description`; the description says when to use the skill, also in the user's words, up to 1024 characters.
- The coach adds to files right above markers such as `<!-- NEW-ENTRY -->`. A marker used by a skill must also be in the templates, or in a pattern of the file inside the skill. Don't rename markers, data keys and files in
  `my/`: users already have them and an update must not break anything for them.
- When you change what happens when, change every place that speaks about it (`coach/CLAUDE.md`, `sessions.md`, the skill).

## How to proceed
1. Work in a new branch of the user's own copy (fork) of the project, one thing = one proposal.
2. Change as little as possible and keep the style of the text around it.
3. Run `python3 build.py --check`. It must end with "checks: all passed". If Python 3 or Node.js is missing, install nothing and say so in the proposal; the check runs on GitHub.
4. Try out a larger change: `python3 build.py --no-video`, unpack a zip from `dist-test/` into an empty folder outside the project and open it in a new chat. There Claude behaves as the coach.
5. Open a pull request: what changes, why and how you tried it out, and one plain sentence for the user: what will get better for them. The coach reads such sentences out to people when a new version
   comes, so a beginner must understand them at once.

Don't change the version (`build-config.json`, `coach/program/VERSION`, `coach/program/CHANGELOG.md`), don't deploy anything to the website and don't merge the proposal into the main branch yourself. Only the maintainer does
that.
