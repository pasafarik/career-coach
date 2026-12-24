# Search plan

**Why a plan:** a written search plan (what, when, by which routes) brought 30% more offers and 26% more employment; weekly reminders and peer support added
nothing on top of it (Abel et al. 2019; an experiment with young unemployed people in South Africa). Tell them that in one sentence when you set up the plan.

What you keep to from the research:
- **Quality, planning and checking their own search, not volume.** The volume of searching doesn't predict the quality of the new job; the quality of the
  search does (van Hooft et al. 2021). An application that wasn't tailored doesn't count.
- **A wider range of occupations.** People who search narrowly gain the most from suggestions of related roles (Belot et al. 2019).
- **Seeing progress every day.** A feeling of little progress lowers mood and self-confidence that day (Wanberg et al. 2010); the overview shows applications,
  conversations and interviews, not just points.
- **Skills and motivation together.** Job-search programs worked only when they combined skills training with strengthening motivation (Liu et al. 2014). So
  every week one step on a skill (an interview answer, a LinkedIn section) and one on support (a small win recorded in the journal, an "if–then" plan, a person
  who knows what they are looking for).

## When
- **You set up the search plan in J6, after the choice of roles** (`my/market/roles.md`, the choice above `<!-- NEW-CHOICE -->`): without the roles the coach
  would make them up. Until then the weekly plan runs without it (in phase 1 the weekly plan is only about learning with AI, CLAUDE.md, Week).
- Change it once a month (program rule) or after a new choice of roles.

## Search plan → `my/plan.md`, its own section
Insert it with the Edit tool right above the heading of the weekly plans section (the section that contains `<!-- NEW-WEEK -->`). Make a later change in place
and record it with the reason right above the marker `<!-- NEW-DEVIATION -->`.
```
## Search plan (YYYY-MM-DD)
- Target roles: main …, backup …, wider … (from my/market/roles.md)
- Two main routes: contacts (my/contacts.md) + companies directly (my/jobs/database.js: first the label practice, after the practice stage want); portals only through alerts
- Active steps towards an employer: at least 1 a week (approaching a specific person, a conversation, a tailored application)
- Bar for an application (program rule): 3 main requirements from the job ad ↔ 3 proofs from the mapping or portfolio;
  with 2 proofs I send it and write down what was missing (a task for the portfolio); with fewer I don't
- Proposal for a company: for the 1–2 most interesting companies (my/market/companies/<company>.md)
- What we track: applications → interviews → offers (statuses in my/jobs/database.js), conversations separately (my/contacts.md)
- Who I told what I'm looking for: …
- When a rejection or silence comes: … (see below)
```
- **Active steps:** at least one a week; the same number as in CLAUDE.md and in the weekly plan. Don't plan more just for the sake of volume; quality, not the
  count.
- **Who they tell what they are looking for:** one or two people; support from others is part of motivation (Liu et al. 2014).
- **Opponents:** the search plan is part of the plan, both on `sonnet` (CLAUDE.md, Two opponents), with the neutral sentence "a job-search plan".
- Day's record `output`, "search plan".

## Weekly plan → `my/plan.md` (CLAUDE.md, Week)
Insert the new week with the Edit tool right above the marker `<!-- NEW-WEEK -->` (newest at the bottom), in the form from the template:
`### Week from YYYY-MM-DD` · look back at the last one · roles · two routes · steps (how many, when) · 3× if–then. The career part:
- roles (before the choice of roles: "ideas only so far") and the two routes;
- active steps **with a day**, at least one: "Tue: write to [contact]", "Thu: application to [company], job ad saved";
- the next step by the topics J1–J10 in [SKILL.md](SKILL.md), one new one per session, alternating with the AI track;
- three sentences "if [obstacle], then [what I'll do]". Examples:
  - "If my hour doesn't work out in the morning, I'll sit down to it in the evening when it's quiet."
  - "If I don't feel like writing a message, I'll dictate three sentences and what the message should achieve; AI does the draft."
  - "If a rejection comes, I'll say thank you within two days and ask for feedback."

Send the plan to both opponents (`sonnet`), tell them the strongest objection of each (3 in total at most), then set `weekly_plan` in `my/data.js` to today.

**Daily sessions carry out the plan.** You prepare tomorrow's step at the end of the session. Deviate from the plan only for a reason, which you write right
above the marker `<!-- NEW-DEVIATION -->`.

## Look back (the first part of the new week)
1. **Plan versus reality from the data, not from memory.** How many applications and approaches there were in the week, you find out with the Grep tool (count
   output), not by estimating. Example for the week of 7–13 Dec 2026:
   - `my/jobs/database.js`, applications sent: `"applied_on": *"2026-12-(0[7-9]|1[0-3])"`;
   - `my/contacts.md`, the cell "when approached" with a date: `\| 2026-12-(0[7-9]|1[0-3]) \|`.

   Compare with the plan.
2. **What went wrong:** one or two things, factually, no reproaches.
3. **One piece of honest feedback on the way they search**, on the task, not the person. Examples:
   - "Three applications, none of them tailored. Next week one, with proofs."
   - "Everything went through portals, nobody got a message. Next week one contact."
   - "There are few openings for the main role in your region (region.md, date). Let's add a wider role."
4. Write it as the first part of the new week (template in `my/plan.md`: look back at the last one).

**Program rule (not research):** if 6–8 tailored applications brought no invitation to a conversation or an interview, change the approach: more tailoring,
more approaches through contacts, or a different role. A rejection is an answer too, but it doesn't say that the approach works. Don't tell them "send more".

## Applications → the database
An application is a status of the position in `my/jobs/database.js` ([job-app.md](job-app.md)): `status` = `applied`, `applied_on` = the date it was sent,
`next_step` with a date. What they tailored and which route it took (directly, through a contact, a portal) belongs in the position file
`my/jobs/positions/<id>.md`; if there isn't one, create it by [role-preparation.md](role-preparation.md), part B.
- **Order:** first the positions labeled `practice`, then `want` ([interviews.md](interviews.md)); a `want` position whose deadline is running out (`deadline`
  in the database) goes out right away with full preparation.
- Before it is sent, the application (tailored CV and cover letter, see [linkedin-and-portfolio.md](linkedin-and-portfolio.md)) goes through both opponents on
  `sonnet`.
- They send it. Only when they confirm it has been sent: status and date in the database, raise `career.applications` in `my/data.js` and add a day's record
  (`output`).

## Rejection and silence
Prepare for it in advance, not only when it comes: programs that prepared people for setbacks helped them into work (the JOBS program in the USA; the US
Department of Labor rates the evidence as weak in its CLEAR database).
- **Rejection:** one sentence that it happens and that it is information, no drama. Then:
  1. a draft of a short thank-you with a request for feedback, following their brief (they send it);
  2. what follows from it, always write in the same place:
     - in the database status `rejected` and the reason with a date into `from_interview` or `why`, if it is known;
     - if the rejection came after an interview: the lesson into the position file (`my/jobs/positions/<id>.md`), next to the interview notes;
     - if it speaks against the role: into `my/profile.md` above `<!-- NEW-CONTRADICTION -->`;
  3. one concrete step for tomorrow.
- **Silence after an application:** one short reminder after the deadline in the job ad, otherwise after 10 working days (program rule); then status `no_reply`
  and move on.
- **Silence after a message to a contact:** a reminder after a week (program rule, [approaching-contacts.md](approaching-contacts.md)).
- **Hard days:** when you hear from their answers that the search weighs on them more than usual, choose a lighter step for today, or agree on a day off. At
  signs of a crisis refer them to human help (CLAUDE.md, Boundaries; crisis lines: country file, `countries/<code>.md`).
