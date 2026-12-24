# LinkedIn, CV and AI portfolio

**Goal:** a recruiter looking for a person to lead AI adoption finds concrete evidence: what the user did, how they verified it and what impact it had in
numbers. Order: **portfolio cases → skills (Skills) assigned to projects and experience → only then 1–3 cases in Featured**. One section per session.

What we know and what we don't:
- recruiters on LinkedIn filter by job title, place and **skills** (LinkedIn, description of the Recruiter tool); no source shows that they read the Featured
  section; that's why Skills come first;
- a prompt to share a certificate on LinkedIn raised new employment by about 6%, mainly for people with a weaker starting position (Athey and Palikot 2024);
- no study shows that their own portfolio beats a CV for non-technical roles; the portfolio is a complement, the CV must stay readable in the classic way
  (positions, years, experience). Measure the effect yourselves (profile views and replies before publishing and after it).

## A. AI portfolio → `my/portfolio/<short-name>.md`
**The AI portfolio is the main output of the program** (`CLAUDE.md`, Goal of the program): projects with AI, at rising levels, each finished one public. A
project has a row in `projects` in `my/data.js` (`CLAUDE.md`, Data and overview): `in_progress` → `done` (case approved and passed the opponents) → `published`
(`where`: LinkedIn, website). When they later improve the project or raise it to a higher level, it is the same project: add an improvement line to the case
and overwrite `level` in the data.

**A case from the evidence of a level is created by the skill `ai-path`** (Evidence of a level: the case, both opponents; the project is `done` only at its
ceiling). Here you only adapt it for the target role (the problem in the language of the role, the result that should be seen first); don't run the opponents
again.

**Here you create only a case outside the evidence of a level.** Where from:
- their own project (what annoyed them, mapping part 05) that doesn't prove a level yet;
- the job search itself: collecting companies with an agent, the table of applications, a proposal for a company;
- work for someone else (a small company they know, an association, a school): the strongest, because others use it.

When the case also meets the evidence for a level, hand it to the skill `ai-path` and don't count it here.

Template: `my/portfolio/_case-template.md`. Read it with the Read tool and create the new case with the Write tool as a new file
`my/portfolio/<short-name>.md`; don't change the template. Add the project row to `my/data.js` right away (`in_progress`, `name` = the heading of the case;
Grep first so there's no second one). Fields: problem, solution, how I verified it, who uses it, **impact in numbers (before → after, how measured)**, what I
learned, level.

**They write it, in their own words;** you watch the structure and the numbers and keep asking.

**Impact in numbers, how to measure it** (the core of the program's goal; without it a case isn't finished):
1. Before the start set the measure: time per run, number of errors per N items, money.
2. Measure "before" by hand over 2–3 runs (stopwatch, counting errors). Write down how.
3. Measure "after" the same way.
4. Not measured = write "not measured" and a plan for how to measure it. Never present an estimate as a measured number.

Ask, one at a time: "How do you know it's faster?" · "How many times did you measure it?"

**What you ask about and watch:**
- The problem in the language of the target role (as a team manager would say it), not technically.
- The solution step by step, understandable for a recruiter; tools by name (Claude Code, a spreadsheet, a connector to e-mail).
- Verification concretely: what they checked, which AI mistake they caught (link to `my/ai-limits.md`).
- **Confidential things going out:** no data of former employers, customers or colleagues. Their own or public data, or anonymized.
- In J6 practice 2 cases as an interview answer (each within 3 minutes), write them into `my/jobs/about-me.md`, the portfolio samples section, and the date
  with the length on the line for what they said aloud ([mock-interview.md](mock-interview.md)): a structured interview is among the best predictors of future
  performance (Sackett et al. 2022).

**Done when** (a case outside the evidence of a level): the fields from problem to level are filled in, the impact is measured (or explicitly "not measured"
with a plan), both opponents (`sonnet`) have been through it and the user approved the case. Then status `done` for the project in `my/data.js` and the day's
record (`output`; when the case stands on a working thing they built today, `build`).

**A finished project goes public** (only with their consent at that moment; pace per SKILL.md, What's next). **One step per session**, in this order:
1. **LinkedIn, project:** into the Projects section, with the skills it proves (section B, items 1–2).
2. **LinkedIn, post** (section B, item 6); it can be just the project description.
3. **Their website**, when they have one ([own-website.md](own-website.md)); suggest it after the first finished project.
4. **Published skill**, when the project stands on their skill `my-…` ([own-website.md](own-website.md), Published skill).

Texts for LinkedIn (project description, post) go through both opponents like other LinkedIn texts. Before publishing check the case for personal and
confidential data. After the first step status `published` in the data; after every step update `where`, the line in the case that says where it is public, and
`my/linkedin.md` (above `<!-- NEW-PUBLISHED -->`). **When they don't want to publish:** write into the journal "doesn't want to publish <project>, ask again in
4 weeks" and until then don't ask. **Improving a published project:** the status stays `published`; add an improvement line to the case and with their consent
update what is public (project on LinkedIn, website), one step per session.

## B. LinkedIn → `my/linkedin.md`
First the **state before** (profile text copied from LinkedIn, with a date; see [online-presence.md](online-presence.md)) and, if they can see it, the number
of profile views, so there is something to compare with. Create the file with the Write tool:
```
# LinkedIn
## State before (YYYY-MM-DD)
[profile text as they copied it; number of profile views, if they can see it]

## Drafts
The coach adds each new draft with a date right above the marker.
<!-- NEW-DRAFT -->

## What is public
What I put on LinkedIn and since when; the coach adds each new line right above the marker.
<!-- NEW-PUBLISHED -->
```

Order of work, one item per session. LinkedIn may be in their language and the labels may differ; have them tell you what they see.
1. **Skills.** 5–10 concrete ones, with evidence. AI skills only those backed by a case in the portfolio or a proven level: for example working with Claude
   Code, briefing AI and checking its output, automation in spreadsheets, data analysis with AI. Add skills from their field (from the mapping). No generic "AI
   enthusiast".
   - Adding: on the profile Add profile section → Core → Add skills; up to 100 skills can be added (LinkedIn Help "Add and remove skills on your profile",
     checked 13 Dec 2026).
   - Add skills to each experience too: they then also appear in the Skills section (LinkedIn Help "Manage your profile Experience section", checked 13 Dec
     2026).
2. **Projects.** Each case from the portfolio as a project, with the skills it proves. The project form may differ; have them tell you what they see on the
   screen.
3. **Headline and summary (Headline, About).** Headline: target role + what they do with AI. Summary: 3 short paragraphs: what they know from their field
   (processes), what they do with AI (concretely), what proves it (1–2 results with numbers, link to the portfolio).
4. **Experience.** For each job 2–4 lines with results from the mapping (part 04). Only numbers they stand behind; replace a former employer's confidential
   numbers with a ratio or a description.
5. **Featured (1–3 cases)**, only once items 1–2 are done. On the profile Add profile section → Recommended → Add featured; a post, article, link or document
   can be added (LinkedIn Help 111587, checked 13 Dec 2026).
6. **Posts (writing about what they did).** For each finished case a short post: problem → what they did with AI → how they verified it → a number → what they
   learned. No exaggeration. Publishing is public content: only with their consent at that moment.

**How it goes:** they write the brief (who the text is for, what it should show, how they will recognize a good text; source material: mapping, portfolio, 3
saved job ads for the target role) → AI writes a draft (above `<!-- NEW-DRAFT -->`) → they rewrite it in their own words → both opponents (`sonnet`) → they put
the text on LinkedIn themselves. Above `<!-- NEW-PUBLISHED -->` write what is public and since when. After 4–6 weeks (program rule) compare with the state
before (views, messages from recruiters) and repeat [online-presence.md](online-presence.md).

## C. CV → `my/cv/`
- `my/cv/base.md`: the main CV. Classic structure (positions, years, companies, results), at the end a short section on work with AI with 2–3 cases and a link
  to the portfolio. They add contact details only in the version they send. Create it with the Write tool; then edit the sections in place:
```
# CV (base)
The coach edits the sections in place and adds a new section right above the marker.

## Headline (target role)
## Experience (positions, years, company, 2–4 results with numbers)
## Education and courses
## Skills
## Work with AI (2–3 cases, link to the portfolio)
<!-- NEW-SECTION -->
```
- `my/cv/YYYY-MM-DD-<company>.md`: the version for a concrete job ad (new file, Write). The bar (program rule): for the 3 main requirements from the ad 3
  pieces of evidence from the mapping or portfolio; with 2 they send it and write down what was missing (a task for the portfolio); with fewer they don't.
  Cover letter at most half a page, the same evidence.
- They write the brief for the CV and the letter (what it should meet from the ad, which evidence to use, how they will recognize it's done); AI writes a
  draft, they edit it.
- Write AI skills as concrete work, not a label: the evidence on their effect in a CV is mixed (in one experiment in Britain no effect overall, Danilov et al.
  2024, working paper; in another a higher chance of an invitation, most for office assistants, Stephany et al. 2026).
- **For sending:** from the finished .md put together a simple page `my/cv/<same name>.html` (Write, one column, common font), open it in the browser and they
  save it as a PDF (Ctrl + P, Mac Cmd + P → Save as PDF), name `Surname-CV-company.pdf`. Before sending they check contact details, accented characters and
  line breaks. The same goes for the cover letter and the proposal for a company.
- Both opponents on `sonnet`; you give them the job ad as a path to the file in `my/market/job-ads/`. They send it; then record it per
  [search-plan.md](search-plan.md) (Applications).

## Opponents and data
| Output | Opponents (CLAUDE.md, Two opponents) | `my/data.js` |
|---|---|---|
| Case from the evidence of a level, adapted for a role | no (it passed in the skill `ai-path`) | the day's record, when they adapted it today |
| Case outside the evidence of a level | both, `sonnet` | the day's record; after approval project `done` |
| Project public: texts for LinkedIn | both, `sonnet` (the case already passed, the text is checked) | the day's record (`output`); project `published`, `where` |
| Project public: website, skill | no (the case already passed; you and they check personal data) | the day's record; `where` |
| LinkedIn texts | both, `sonnet` | the day's record (`output`) |
| CV and letter for a job ad | both, `sonnet` | the day's record; after sending increase `career.applications` |
| Own website ([own-website.md](own-website.md)) | no (the cases already passed; you check personal and confidential data) | the day's record (`build`, when they built it and it works) |
