# Choosing roles

**Goal:** 2–3 roles the search aims at: where the user makes use of what they know, where they have a chance in the region, where AI helps the work, and where
they can **lead AI adoption and prove the impact** (goal of the program). You go through each role in **four points + their wishes**.

You promise neither a pay premium nor "a role AI won't replace". Why, in one sentence, when they ask:
- job ads with AI skills do offer 23–28% higher pay (Oxford 2025, Lightcast 2025), but Danish data on people who started using chatbots found no effect on
  earnings (Humlum and Vestergaard 2025);
- indicators of AI exposure measure the overlap of tasks, not job loss (ILO 2025; a national source, if there is one, is in the country file).

**When to start:** once the database holds at least 20 analyzed positions from at least two sources ([job-app.md](job-app.md), version 3). Choosing from a list
that hasn't been analyzed makes no sense.

## In how many sessions
6–8 sessions in total: steps 1 and 2 together, 3 in two, 4, 5 in one or two, 6 and 7.
1. **Role hypotheses:** from the cards in `my/market/roles-up-close/` (J3) pick 3–5 that caught their interest, and 2–3 of those to assess.
2. **Source material:** positions from the database (`my/jobs/database.js`) and saved job ads, at least 3 per role; the map of the region with one count of
   vacancies per role ([market-and-companies.md](market-and-companies.md)).
3. **Profile v1** ([strengths-and-weaknesses.md](strengths-and-weaknesses.md)) in two sessions; the choice builds on its gaps.
4. **Criteria and their weight** (below, items 1–3), before assessing starts.
5. **Assessment** of two to three roles (points 1–5 below), one or two per session.
6. **Decision** (order, main / backup / broader) with both opponents in a separate session.
7. **Scores and labels of positions** (below, items 4–5).

## Where roles come from (hypotheses)
1. **From the mapping:** the industry and processes they know from the inside (parts 03 and 04), and what they enjoyed (05).
2. **Widening the circle:** suggest 3–5 related roles as hypotheses, not as fact. Suggesting related occupations widened the search and raised the number of
   interviews, most for people who searched narrowly (Belot et al. 2019). Question: "Where else do people do work similar to [activity from the mapping]? For
   example at a public office, in a manufacturing company, in a hospital, at a supplier."
3. **Experience + AI as an advantage:** in the US mainly beginners lost work (ages 22–25, −13% in the occupations most exposed to AI), experienced people did
   not (Brynjolfsson et al. 2025; a description of data, not proof that AI is the cause). Aim at roles decided by knowledge of the industry with AI work on
   top, not at junior positions in the most exposed occupations.
4. **Not by the word "AI" in the title:** about 1 in 500 job ads worldwide on LinkedIn asks for AI literacy (LinkedIn 2025). Look for roles that own a repeated
   process or a team where the work with AI can be improved, even if they have ordinary names.

**Types of roles to verify.** Start from the mapping; this list is only for widening the circle, not market data. Verify every role on real job ads in their
region.
- office and operations: operations coordination, back office (orders, complaints, invoicing), management assistance;
- manufacturing and logistics: production planning, dispatching, warehouse and stock management, quality control;
- accounting and finance: invoicing, receivables, payroll;
- health and social services: administration of a doctor's practice or a facility, appointments, records;
- education and public administration: administration of a school or an office, coordination of digitization projects;
- retail and services: customer care, management of product data and e-shop content, internal processes.

**Recording the hypotheses:** `my/market/roles.md`, each one right above `<!-- NEW-ROLE -->` (file template below). The day's record `output`, "possible
roles".

## Four points + wishes
1. **What they can already do from the role.** Take 3 saved job ads for the role (`my/market/job-ads/`). List 5–8 main tasks and for each: proven (link to the
   mapping or portfolio) / only a claim / missing. Result: "proven X of Y".
2. **Chance in the region.** One source with a count as of a date is enough: the count from their app ([job-app.md](job-app.md)) or from `my/market/region.md`;
   remind them that public employment service data hold only the vacancies reported to it (details: country file, `countries/<code>.md`). A second source only
   when you don't trust the number (such as zero for a common role): they open one saved search on a job portal. Don't add sources up, no estimates.
3. **Does AI help in the role, or replace the core of the work?** Go through the tasks from point 1 one by one: AI can do it alone / AI helps a person / mainly
   a person (judgment, dealing with people, coordination, work on site, decisions with responsibility). It is **material for a conversation, not a verdict**;
   tell them so. When the core of the role (most tasks) falls under "AI can do it alone", it is a risk; write it down.
4. **Can they lead AI adoption in it and prove the impact?** Look for signs:
   - the role owns a repeated process with a measurable result (time, errors, money);
   - there are people who would use the improvement (team, colleagues, customers);
   - the company talks about digitization or AI (website, job ads, news; with a link), or on the contrary hasn't started yet (an opportunity);
   - the data for measuring before → after can be obtained.

   What you can't read from the website is a question for a conversation with a contact (`my/contacts.md`).
5. **Their wishes** (from the mapping, part 06): what fits, what doesn't, does the role break something they definitely don't want?

Recording: the assessment into `my/market/roles.md` right above `<!-- NEW-CHOICE -->`. The day's record `output`, "role assessment: [role]". The opponents come
only at the decision.

## Decision (separate session)
- Order the roles so that they connect chance and wishes: recommendations that connect a person's wishes and their chance of being hired work best (Bied et al.
  2026, preprint).
- Choose the **main** role, a **backup** and one **broader** (so that the search isn't narrow).
- Pay: only from a source. Pay from a job ad (link, date), or official pay statistics by occupation and region (country file). Never by gender.
- They decide. Send the choice of roles including the criteria to both opponents, model `sonnet`: the paths to `my/market/roles.md` and `my/jobs/database.js`
  and the neutral sentence "choice of target roles (the choice with today's date)". Tell them what holds in the choice, and the strongest objection of each
  opponent (3 in total at most).
- When this makes the goal more precise, write it into `my/profile.md` (above `<!-- NEW-GOAL -->`, with a date) and overwrite `goal` in `my/data.js`, only with
  their consent.
- The day's record `output`, "choice of roles". Now it is time for the search plan ([search-plan.md](search-plan.md)).
- Repeat the choice once a month (program rule), or when the chances change (new data, interviews, replies to applications).

## Criteria (before the assessment) and labels of positions (after the decision)
**Criteria first, positions second.** Whoever sets them only over a concrete offer chooses by what they already like.
1. "In a year, how will you know it was a good choice?" From the answer, the wishes (mapping 06) and the goal put together **6–8 criteria**, for example: work
   they enjoy · can lead AI adoption there · boss and team · pay · commute or work from home · where they can move up.
2. For each a weight 1–3 (3 = not without it) and in one sentence what is good ("within 40 minutes", "a range from …"). At most three threes.
3. Write them into the database (`criteria`, [job-app.md](job-app.md)). The opponents assess them together with the choice of roles.
4. **Go through the positions:** scores only where there is a fact; what isn't known stays empty. Then they label `want`, `practice`, `unsure` or `no` and give
   the reason. Discuss the difference between the score and their label: "This one has the most points and you don't want it. Why?"
5. Criteria can be changed, but always for all positions at once and with a reason.

They keep adding labels as positions and interviews come in; `unsure` is not a debt.

## File `my/market/roles.md`
Create it with the Write tool at the first hypotheses:
```
# Roles

## Possible roles
The coach adds each new role right above the marker: date · role · why (link to the mapping) · what to verify · assess yes / no.
<!-- NEW-ROLE -->

## Assessments and choices (newest at the bottom)
The coach adds each new assessment or choice right above the marker.
<!-- NEW-CHOICE -->
```
Assessment of one role (above `<!-- NEW-CHOICE -->`):
```
### Assessment: [role] (YYYY-MM-DD)
1 What I can do: proven X of Y (tasks and evidence: …; job ads: …)
2 Chance: [count] as of [date], [link]
3 AI helps / replaces: …
4 Lead AI adoption and prove the impact: …
Wishes: …
```
Decision (above `<!-- NEW-CHOICE -->`):
```
### Choice (YYYY-MM-DD)
| Role | 1 What I can do (proven X of Y) | 2 Chance (count as of a date, link) | 3 AI helps / replaces | 4 Lead AI adoption and prove the impact | Wishes | Order |
|---|---|---|---|---|---|---|
Main: … · Backup: … · Broader: …
Why this way (3 sentences): …
When again: [date]
```

## AI first in this step
AI lists and compares the tasks from the job ads; in how many ads which skill repeats you find with the Grep tool, not by an estimate. They verify two ads and
decide. Where AI sorted a task wrongly or made it up, write it into `my/ai-limits.md`.
