# Career Coach (beta)

A program for the Claude app (Code tab). It leads a person who is afraid that AI will replace them to a job where they are the one bringing AI in, and can prove what it achieved. It is written for someone who
is just starting with AI and has no technical background.

The instructions are in English; **the coach speaks the user's language**. Czech and English have their own tone, approved sentences and templates, other languages work without them.

**Look at it first:** https://mojekariera.pages.dev/en/ explains how to start the coach. A ten-minute video (English voice and slides, Czech subtitles) is on the [Czech page](https://mojekariera.pages.dev).

**Beta:** the coach works and is still being improved. **What changed in each version:** [Releases](https://github.com/pasafarik/career-coach/releases).

## How to suggest an improvement
Choose what is closest to you. You don't need Claude for it.

1. **In words.** The **Issues** tab at the top → **New issue** → **Idea or problem**. Write what doesn't fit or what you would add, a few sentences are enough.
2. **By editing the text in the browser.** Open a file, click the pencil and confirm **Fork this repository** if GitHub asks (it makes your own copy, nothing changes here). Edit the text, click **Commit changes…**,
   then **Propose changes** and **Create pull request**.
3. **With your own Claude Code.** Make your own copy with the **Fork** button, open the whole project in Claude Code (not just the folder `coach/`) and say what you want to change. It reads the rules from
   [CLAUDE.md](CLAUDE.md) by itself. The check needs Python 3 and Node.js; if you don't have them, it runs on GitHub.

You need a free GitHub account for all three.

**What happens then:** the proposal goes through an automatic check and the maintainer accepts it, returns it or rejects it. **Nothing gets into the program without the maintainer's approval,** and only the maintainer
releases a new version. By sending a proposal you agree that it is published under the same licence as the program.

## What helps the most
- A place where you as a beginner wouldn't know what to do next, or where something would put you off.
- **Your language and your country.** How to add them: [coach/languages/README.md](coach/languages/README.md) and [coach/countries/README.md](coach/countries/README.md).
- Tasks with AI that a person without a technical background would enjoy and learn something from.
- Claims that are no longer true or have no source.
- What can be left out. Shorter is better.

## What is where
| Where | What is there |
|---|---|
| [coach/program/sessions.md](coach/program/sessions.md) | the order of sessions and what happens in them; **start here** |
| [coach/CLAUDE.md](coach/CLAUDE.md) | the core of the coach: how it speaks, what it does every day, what it never does |
| `coach/.claude/skills/start/` | the first six sessions and the order of further topics |
| `coach/.claude/skills/ai-path/` | learning with AI: projects, levels 1–12, examples, exercises |
| `coach/.claude/skills/career/` | looking for a job: roles, companies, LinkedIn, interviews |
| `coach/.claude/skills/explain/` | explaining terms and the principles of working with AI |
| `coach/.claude/agents/` | three helpers: a recruiter, an opponent and a reader of the web |
| `coach/languages/` | how the coach speaks a language, with sentences approved by a native speaker |
| `coach/countries/` | facts valid in one country: offices, job portals, law, crisis lines |
| `coach/program/templates/` | the empty files the coach copies for the user, and the progress overview |
| `web/` | the website and the installer |
| `build.py`, `tests/` | checks and packaging |

## What to watch out for
- **No personal data and nothing internal from companies,** not even in issues. Write examples in general terms.
- **Make nothing up.** Every number and claim needs a source and a date.
- **Write briefly and in ordinary words.**

## Licence
[GNU GPL 3.0](LICENSE), © 2026 pasafarik. You may use, copy and change the coach freely. If you pass a changed version on, pass on its source text too, under the same licence.
