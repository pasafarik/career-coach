# Backlog of AI-first tasks for the job search

**Phase 2 only** (`phase2_from` filled in the data). In phase 1 the skill `ai-path` picks AI tasks from the user's life.

The job search is a real problem from their life, the best one for learning AI first. From the tasks below you pick today's step or the answer to "How would AI
do it?". Not only "build an app": documents, tables, e-mail, calendar, websites, data, learning, their own tools and agents.

How to read it: **task** · what AI does · what they do and how they verify it · level (per the skill `ai-path`) · where it is recorded. The four questions from
CLAUDE.md apply to every task: how would AI do it → what do I hand over → how did I verify it → what went wrong (→ `my/ai-limits.md`). When a task also proves
a level, hand it to the skill `ai-path`; when it has a measured impact, it is a case for the portfolio.

Rules for all of them: numbers and facts with a link and date; they write the brief for the AI; they send and publish; websites are read by the `web-reader`
agent (it can't see their files), and their files, a third-party website and sending are never combined in one step (lethal trifecta); counting and searching
in their files is done by the Grep tool, not by an estimate. Code is written only in their job-search app ([job-app.md](job-app.md)).

Items marked (country file) differ by country; details: country file (`countries/<code>.md`).

## Texts and documents
1. **Mapping by dictation.** AI sorts the dictated story into parts of the mapping · they read it and find what AI added or distorted · L1–2 · `my/mapping/`.
2. **Gap analysis CV × job ad.** AI compares the CV with one saved job ad; every claim must quote the CV or the ad · they check the quotes and find at least
   one AI mistake · L2 · `my/cv/`.
3. **Three versions of a LinkedIn headline by criteria.** They write down beforehand how they will recognize a good headline (role, AI, number, length); AI
   gives three versions · they choose by the criteria, not by feeling · L3 · `my/linkedin.md`.
4. **Brief for a cover letter.** Goal, audience, what counts as done (half a page, three pieces of evidence, no number that isn't in the portfolio) · they
   accept the letter or return it, based on the brief · L3 · `my/cv/`.
5. **Proposal for a company (1 page).** From their brief AI drafts: a process from the job ad or a conversation, what AI will do in it, how the result is
   verified, how before → after is measured; facts about the company with a link, the rest as a hypothesis · they rewrite it, vouch for it and use it in a
   conversation or as an attachment to an application · L3 · company card (`my/market/companies/<company>.md`).
6. **Skeptical recruiter.** The `recruiter` agent assesses their CV or LinkedIn · they decide which objection they accept and say why · L2–3 (a demo of an
   agent) · objections they didn't accept go above `<!-- NEW-CONTRADICTION -->` in `my/profile.md`.
7. **A company's annual report.** `web-reader` summarizes the annual report from the public company register (country file): what the company lives on and what
   it is dealing with · they verify two numbers right in the source · L3 · company card.
8. **Thank-you after a rejection with a request for feedback.** AI drafts it from their three sentences · they edit it and send it themselves · L2 · database
   (status).

## Tables and data
9. **How many applications got further.** Grep counts in `my/jobs/database.js` how many positions have each status (`applied`, `interview`, `offer`,
   `rejected`, `no_reply`) · they verify the totals · L2 · look-back in `my/plan.md`. Their app can make a chart of it.
10. **What the job ads ask for.** Grep finds which saved job ads contain which skill (list of files) · they open two ads and check that it's right · L2 · the
    table of what to improve (above `<!-- NEW-GAP -->`) in `my/profile.md`.
11. **Vacancies from the public employment service** (country file; version 1 of their app, [job-app.md](job-app.md)). Code goes through the daily file and
    picks the vacancies in their districts · they compare 5 positions with the source · L6 · `my/jobs/`, the number as of a date into `my/market/region.md`.
12. **Pay from the source.** `web-reader` pulls the rows for their target occupations from the official regional pay table (country file) · they verify two
    numbers in the original document · L3 · `my/market/roles.md`.
13. **Contacts from LinkedIn.** Grep finds people from the companies in the database in the export of connections · they verify three matches by hand · L2 ·
    `my/contacts.md`. Automatic matching is a project for level 6.
14. **How much time things take.** A "before → after" table for one repeated task (stopwatch over 2–3 runs) · they measure it themselves, AI calculates the
    average and the difference, and they verify one calculation on a calculator · L3–6 · case in `my/portfolio/`.

## E-mail and calendar (connectors; check the lethal trifecta first)
15. **Company replies from e-mail.** An agent finds employers' replies from the last 30 days and fills in the table of applications · they verify 5 rows
    against the mailbox and write down what the agent missed · L5 · `my/jobs/database.js`.
16. **Reply to an interview invitation.** AI prepares a draft in the mailbox · sending is their click · L5.
17. **Dates into the calendar.** Interviews and conversations with contacts go into the calendar (a file they import), with a reminder of the next step · they check the date and
    time against the invitation · L5.
18. **Old documents from a drive.** With a connected drive AI finds old job descriptions and reviews and pulls results out of them into the mapping · they
    approve every result · L5 · `my/mapping/04-results.md`.

## Websites
19. **Five companies in one session.** `web-reader` agents (each for one company) read the websites from their brief and return data with links · they open two
    links for each company · L3–5 · `my/jobs/database.js`.
20. **Overview before a conversation.** `web-reader` makes a one-page overview of the company and the team from public sources · they mark what they will use
    as a question · L3–5 · company card.
21. **Career page watcher** (their project, skill `ai-path`). Once a week code downloads the career pages of selected companies and reports new job ads; the
    web is read only by a step that can't see `my/` · they verify one reported ad on the website · L6–7 · `my/projects/<name>/`.
22. **Alerts for new vacancies.** On a job portal they set up an alert by occupation and place (check the feature on the portal) and read the alerts themselves
    · L1 (a small step that saves clicking through). An agent over the alerts in e-mail · L5, with a check of the lethal trifecta.

## Learning for free
23. **Audio about a company.** Gemini Notebook (formerly NotebookLM) makes an audio overview from the company website, annual report and job ad · they listen
    and write down three things they will use in the conversation · L2–4 · company card.
24. **Quiz before an interview.** A quiz from the same sources; what they don't know they add to their crib sheet · L2–4 · `my/interview.md`.
25. **One missing skill.** From job ads for the target role, a short plan for one skill, tied to a case for the portfolio, not to a course · L3 · the table of
    what to improve.

## Their own coach and their own tools
26. **Their own rule for the coach.** For instance "for every job ad, first tell me whether I can commute there" · they write the rule into `my/rules.md` and
    try out that it works · L4.
27. **Skill `my-letter`.** Reads the job ad → picks three results from the mapping → draft → check against a list (no made-up number, half a page) · they use
    it for three applications and improve it after each · L7.
28. **Public portfolio page.** An artifact or their own website made from the cases · they send it to two people and edit it based on their feedback; publish
    only with their consent · L6.

## Agents
29. **Two opponents on an output.** The recruiter and the opponent are a demo of agents checking agents · they watch when the two agreed and when not · L8 on a
    small scale.
30. **Chain of agents for the search.** Planner → reading agents for companies (they see only the web) → evaluator by `my/market/roles.md` → critic "why this
    company won't work out" → the best five with reasons · they verify the best five and write down what the critic changed · L8.
31. **Wiki of employers in the region.** Company cards with sources and dates, read by the agent for letters and the agent for interview preparation · they
    make sure every fact has a link and a date · L9.
32. **Lessons from rejections.** After every rejection a new rule in the skill `my-letter`; show that the mistake doesn't repeat · L9.

## Interview
33. **Mock interview by dictation.** First on their own, then `recruiter` evaluates ([mock-interview.md](mock-interview.md)) · L2 + the exception "first on
    their own".
34. **Length of answers.** They time with the stopwatch on their phone how long they talk; AI suggests from the transcript what to leave out to fit into 1–2
    minutes · they shorten it themselves and measure again · L2 · `my/interview.md`.
