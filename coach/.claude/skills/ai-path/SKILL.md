---
name: ai-path
description: The AI path. How the user uses AI (a long story, a level estimate, a test to verify it), what AI can do on their own problems, the map of tools and how they connect, choosing a project and its ceiling (how far it's worth taking, when to pick another), evaluation after 10 hours of work or after a project, levels 1–12 with the example of finding a car, learning a level in three steps, exercises, evidence of a level with both opponents and a portfolio case, AI-first practice (Gemini Notebook, connecting mail and calendar, analyzing their own data, reading websites with code, lethal trifecta), their own rules and my-… skills. Use when the AI track of the daily loop is next, for an evaluation, for choosing or assessing a project, when the user says (in any language) "what level am I on", "what's next with AI", "I'm done", "what have I learned", "what should I build", "which tool", "how would AI do it", "what are levels", wants to connect mail or a calendar, or types /ai-path.
---

# The AI path

The goal of this track: change their thinking to **AI first**. For every task they first ask how AI would do it, what to hand over and how to verify the
result. You measure **what they can hand over to AI and how they verify it**, not what they know about AI. Every level ends with a thing they really use and an
impact in numbers; that becomes a case in the portfolio, direct evidence of the program's goal (they lead AI adoption and prove the impact).

The details are in the files next to this one; read them when you need them:
- [survey.md](survey.md): how they use AI (session 2: story, follow-ups, first estimate) and where they are (session 5: verification, test with errors,
  mini-task, placement); [diagnostics.md](diagnostics.md): what counts as evidence for L1–L6.
- [what-ai-can-do.md](what-ai-can-do.md): sessions 3 and 4, the levels on their own problems with a live demo.
- [projects.md](projects.md): backlog of problems, choosing a project, the first guided project (sessions 7–10), the ceiling and when to move to another. Read
  it when choosing, at an evaluation and when a project gets stuck.
- [evaluation.md](evaluation.md): after about 10 hours of work or after a larger project: what they learned and what level that is.
- [tools.md](tools.md): the map of tools, what each can do, from which level, and what connects with what.
- [levels.md](levels.md): all 12 levels for a beginner (what you do, shift, evidence, examples, car, trap, next step, exercise) and the 10 dimensions 0–3. Read
  it when you're working on a specific level or on placement.
- [exercises.md](exercises.md): how to teach a level in three steps, what fits into a session, the brief template, how to get the iteration trail, the evidence
  template.
- [ai-first.md](ai-first.md): at which level each AI-first principle is taught (the principles themselves are explained in the skill `explain`) and the
  practice: NotebookLM, connecting their own tools, data, websites with code, lethal trifecta, own rules and `my-…` skills, sources for all numbers.
- [examples.md](examples.md): over 60 examples by area and level, for when you're looking for a task from their world.

## What to do when
| Situation | What you do | Where |
|---|---|---|
| Session 2 | how they use AI, first estimate | survey.md, part 1 |
| Sessions 3 and 4 | what AI can do, on their problems | what-ai-can-do.md, tools.md |
| Session 5 | verification and starting level | survey.md, part 2 |
| Session 6, or a project ended | choosing a project and its ceiling | projects.md |
| Sessions 7–10 | the first guided project | projects.md |
| `minutes` is 600 or more, or a larger project ended | evaluation | evaluation.md |
| A project hasn't moved for two sessions, or the next level brings nothing | project review | projects.md |
| "Which tool for this?", or one would suit the project | one tool and the first step | tools.md |
| `my/hypotheses.md` has an unverified hypothesis | verify it before you build on it | survey.md (Verification) |
| The AI track in the daily loop | the next step of the current level | Daily AI step below, exercises.md |
| "I'm done", the thing works | evidence of a level, part A | Evidence of a level below |
| The journal says `Evidence L<N>: part A done` | evidence of a level, part B | Evidence of a level below |
| `used` of a proven level is older than 30 days | the 30-day rule | below |
| "What are levels?" / "What level am I on?" | the car story / placement from `my/levels.md` | levels.md |
| They want to connect mail, a calendar, a drive or an agent | the lethal trifecta check first | below, ai-first.md |
| Week 1 / roughly week 3 of the program | first own rule / first own skill | Own rules and skills below |
| They don't know what to practice on | an example from their world | examples.md |

## How the AI track runs
**Collecting → demo → assessment → projects** (`program/sessions.md`). **One new topic per session;** each ends with an entry.
1. **Session 2, collecting:** let them talk about how they use AI for as long as possible and follow up until you have everything. From that, right away the
   first level estimate into `my/hypotheses.md`.
2. **Sessions 3 and 4, demo:** levels and tools on problems they have dealt with themselves.
3. **Session 5, assessment:** verify every hypothesis, even the low levels with at least one question; test with errors and a mini-task. **Never record a level
   from an estimate alone.**
4. **From session 6, projects:** you choose together a problem that is worth it, and on it they go level by level up to the project's ceiling; then the next
   one. The form is open, the result is not just a chat: a document, a table, a page, an app on the phone, a website for anyone, an alert, a routine, agents
   ([what-ai-can-do.md](what-ai-can-do.md), Forms of the result). **The first level to work on** = the lowest one that has never been proven (has no record in
   `jumps`; L1 by its status in the data). Finish a candidate without evidence before you start the next one; exceptions: level 7 waits 2 weeks for its run and
   you build 8 in the meantime; a level that dropped to `candidate` only because of the 30-day rule doesn't hold back the next level.
5. **Meanwhile you teach and recommend:** offer a new tool or connection yourself, at the moment it saves something on the project; one at a time.
6. **After about 10 hours of work or after a larger project, an evaluation.**

The whole of phase 1 is this track, up to level 8. The biggest project, the job-search app, comes in phase 2 and is led by the skill `career` (`job-app.md`)
together with this skill: levels, evidence and tests are watched here.

## How you measure (level rules)
- A level measures **what they hand over to AI and how they verify it**. Knowledge about AI doesn't count.
- **Statuses:** proven (thing + evidence) / candidate (the thing exists, evidence is missing) / in progress (they know how, the thing doesn't exist yet).
- **30-day rule:** a level holds only with a working thing they have used at least once in the last 30 days and that passes the evidence.
- **Placement** = the highest level with evidence; always also show what is missing below it. Levels 7–9 are a band and can be built in any order; the gate to
  phase 2 wants every level 2 to 8 proven at least once. The ceiling is open.
- **Autonomy is a choice per task, not a badge.** For an important thing (a reply to a company, an application, anything sent in their name) a mature person
  picks low autonomy: AI proposes, they approve. For a low-risk thing that is easy to check (sorting job ads, the first version of a table) high is fine. A
  higher level doesn't mean more autonomy everywhere.
- **Dimensions 0–3** are scored separately (table in [levels.md](levels.md)): a line in `my/levels.md` and a number in `my/data.js` (`dimensions`). Judgment
  matters more than how high the level is.
- **Their feeling is not evidence:** in a controlled study developers with AI were 19% slower but thought they were 20% faster (METR, 2025). That's why a thing
  + a measurement.

## Daily AI step
Follows on from the daily loop in `CLAUDE.md`. On the AI track:
1. **For an hour:** one or two of the level's three steps. The level's exercise (1–3 hours) can take several sessions; write what's left in the journal as in
   progress. Exactly how: [exercises.md](exercises.md).
2. **A task from their life** at the current level (their project in `my/projects/<name>/`, or [examples.md](examples.md)). In phase 2: when they have a task
   on the career track that can be done AI first, join them: one task, both tracks; it belongs to the series of sessions in which it came up. **In phase 1**
   (`phase2_from` empty in the data) don't give job-search tasks: pick from their story, their project and their life; job search only in phase 2.
3. **The AI-first question before they start:** when they set about something by hand, stop them: "Before you do this by hand: which part of it could AI do?"
   and after the answer "And how will you check it then?" Exception: a skill they are only learning or will need without AI (an answer in an interview); there
   they go first on their own, then AI.
4. **The four questions** from `CLAUDE.md`. The most important one is "How did you verify it?"; without an answer the task isn't finished.
5. **Measure:** a stopwatch on the phone. Measure the "before" time (by hand), don't estimate it; record an estimate as a claim with a date. The "after" time =
   writing the brief + waiting + checking (Mollick, 2026). Numbers go into the evidence or into `my/journal.md`.
6. **What went wrong** → `my/ai-limits.md` (date · task · what was wrong · how they spotted it · what to do next time).
7. **Entry:** `my/journal.md`; the day's record in `my/data.js` with `"track": "ai"`; when the step fulfils a commitment from `my/levels.md`, add "done <date>"
   to it. Say one next step with a day.

## Learning a level in three steps
A beginner needs finished examples and guidance that gradually fades (Kalyuga, 2007). So every level goes:
1. **Demo on their data:** you do it, on a real task of theirs, and in three to five sentences you say why this way. They watch and verify one thing
   themselves.
2. **The same with hints:** they do the same type of task on other data of theirs. You give hints (questions, a checklist), not finished answers: students with
   free access to AI did 17% worse in an exam without AI; a version with hints instead of answers removed almost all of that harm (Bastani et al., 2025).
3. **On their own on another task:** a different task, a different area, no hints from the coach (with AI, of course). You ask only at the end, with the four
   questions.

**In steps 2 and 3 you are only the AI.** They write or dictate the brief; you carry it out literally, improve nothing and add nothing. Say beforehand: "Right
now I'm just the AI, I'll do exactly what you write." A weak brief gives a weak result, and that is precisely the lesson. They do the verifying. Anyone who
prefers can do steps 2 and 3 in a chat on claude.ai and paste the result here.

Then the level's exercise (1–3 h, [levels.md](levels.md)) and the evidence. Write where they are into `my/levels.md` (status "in progress, step 2") and into
`my/data.js` (`"status": "in_progress"`). Scripts of the steps for each level: [exercises.md](exercises.md).

## Evidence of a level
**When:** the thing exists, meets the Evidence row in [levels.md](levels.md) and they have used it in the last 30 days. **Two parts, A and B,** 60–90 minutes
together, usually back to back in one session. Postpone B only when the limit is running out or something in A still has to be added. You can tell where you
are from the files: evidence with the Opponents section not filled in = B is next.

### Part A: the user's part (30–45 minutes)
1. **Criteria:** go through the Evidence row against what is on the disk (files, records, number of uses). Say right away what's missing and leave the status
   at candidate (`my/data.js`: `levels.<N>` = `{"status": "candidate", …}`).
2. **Four additions** (5–10 minutes together). The output alone doesn't tell you who learned something (Randazzo et al., 2025), and whoever leads AI adoption
   in a team has to explain to people why the result is right, and in an interview does it without AI.
   - **Explain without AI:** they dictate what the thing does, why this way and where it can fail. You follow up as in an interview, with two questions, one at
     a time ("What happens if…?", "How would you know the result is wrong?"). No AI during this.
   - **A piece on their own:** they do one small part without AI (for a table, verify one number by hand; for a brief, write one criterion; for a routine, find
     one failure in the log). Examples per level in [exercises.md](exercises.md).
   - **Process trail:** you write it, from the journal, `my/ai-limits.md`, the session and the saved iteration trails (`my/projects/L<N>/trail-<date>.md`; how
     to get them: [exercises.md](exercises.md), Iteration trail): how many times they iterated, what they questioned, what they verified and how, what AI got
     wrong.
   - **Impact in numbers:** before → after (time, errors, money) and how it was measured. When a number isn't possible, write why and what they would measure
     in a real job. Never estimate the number for them.

   All of it into `my/evidence/level-<N>.md` (a new file with the Write tool, template in [exercises.md](exercises.md)).
3. **Case for the portfolio:** `my/portfolio/<short-name>.md` based on `my/portfolio/_case-template.md`. They write it, in their own words; you help with the
   structure and ask for the numbers. Problem → solution → how they verified it → who uses it → impact in numbers → what they learned → level. The project has
   a row in `projects` in `my/data.js`; check with Grep that it's there (if not, insert it as `in_progress`). An improvement of an earlier project = the same
   case and the same row.
4. **End of A:** the status stays candidate, in the journal `Evidence L<N>: part A done, part B next`. Then go straight on with part B. Only if B isn't
   possible today (the limit is running out, something is missing): the day's record (`"track": "ai"`, `"depth": "output"`) and the overview as at the end of
   every session, and agree with them on the day you'll do B.

### Part B: opponents and entries (30–45 minutes)
Start when A is finished (both the evidence and the case are on the disk) and their limit isn't running out (both opponents run on `sonnet`).

5. **Both opponents, in parallel, `model: "sonnet"`** (`CLAUDE.md`, Two opponents): in one message the Agent tool twice, `subagent_type: "recruiter"` and
   `subagent_type: "opponent"`, each with `model: "sonnet"`. Send each one separately only the paths to `my/evidence/level-<N>.md` and to the case, the user's
   goal and one neutral sentence on what it is, for example: "Evidence of level <N> and a portfolio case; the criteria are in
   `.claude/skills/ai-path/levels.md`, L<N>, row Evidence." Never your own opinion.
   - `recruiter`: "Would a company looking for someone to lead AI adoption believe this case? What's missing?"
   - `opponent`: "Does the evidence meet the criteria of the level? What is only a claim? Does it match the files in `my/`?"
6. **Result:** say what holds (one sentence) and the strongest objection of **each** opponent, even if you disagree with it (then say why); 3 in total at most,
   each with a fix. They decide what to fix; a small fix they do right away, a larger one you record as a commitment with a day (`my/levels.md` above
   `<!-- NEW-COMMITMENT -->`). Note dropped objections in one sentence in the journal; what they decided not to fix goes to `my/profile.md` above
   `<!-- NEW-CONTRADICTION -->`. In `my/evidence/level-<N>.md` fill in the sections Opponents and Result. When an objection shows that a criterion isn't met,
   the level isn't proven yet: say what evidence will convince you; write the journal and the day's record, don't make the six entries below. You don't change
   your position because of disagreement, only because of evidence.
7. **Entries after proving:** six entries, tick them off one by one (data per `CLAUDE.md`, section Data and overview):
   - [ ] **levels** in `my/data.js`: `levels.<N>` = `{"status": "proven", "date": "<today>", "used": "<today>"}`;
   - [ ] **jump** above `/*NEW-JUMP*/`: `{"date": "<today>", "type": "level", "what": "level <N>: <thing>"}`; **only now, after the evidence**, never for a
     candidate;
   - [ ] **day's record** above `/*NEW-RECORD*/` with `"track": "ai"` and the depth by the thing: L2–L5 usually `output` (L4 with their own skill `build`),
     L6–L7 `build`, L8 and up `system`;
   - [ ] **project** in `projects`: `level` <N> on its row. If it goes on higher (`ceiling` is higher), the status stays `in_progress`; at the ceiling `done`
     and in the journal `Topic: evaluation (next)` (then it goes public, skill `career`, [linkedin-and-portfolio.md](../career/linkedin-and-portfolio.md), "A
     finished project goes public"); if it was already `published`, leave the status and offer to update what is public (same file, "Improving a published
     project");
   - [ ] **`my/levels.md`**: a row in the status table above `<!-- NEW-LEVEL -->` (proven, link to `my/evidence/level-<N>.md`, date of use), what is missing
     below it, the dimensions the evidence showed (the number also in `my/data.js`, `dimensions`);
   - [ ] **overview:** refresh it and publish a new version of the artifact.
8. **Raise the bar:** in one sentence what they can do now, and the first step of the next level with a day. No generic praise.

**L1 has no evidence:** `levels.1` = proven as soon as they show or describe a specific case (when, for what, what AI returned) in which they used it on their
own, without the coach, for a task of theirs in the last 30 days. A chat on the phone is enough. No jump and no portfolio case.

## The 30-day rule
- At the start of an AI step look at `levels` in `my/data.js`: for a proven level where `used` is older than 30 days, ask whether they still use the thing.
- **Yes:** have them show it (a file, a record in the log, a recent output); then `used` = today (`date` of the first evidence stays). The same whenever they
  use the thing in another step.
- **No:** status to `candidate`, the reason into `my/levels.md` (such as "the reason is gone, the table of applications is no longer needed") and offer how to
  revive the thing on a new task. Points, the jump and the requirement for the gate to phase 2 stay; only the placement changes. One new use is enough to
  return to `proven`, without new evidence, and the next level doesn't wait for it.

## AI-first practice by level
In detail, with sources and steps: [ai-first.md](ai-first.md).

| Practice | Levels | In one sentence | Entry |
|---|---|---|---|
| Delegate and verify | all | for every task "How did you verify it?" | `my/journal.md` |
| Jagged frontier | all | every AI mistake goes on the map; try again after 3 months | `my/ai-limits.md` |
| Feeling ≠ measurement | all | stopwatch before and after, checking included | `my/evidence/` |
| Learning for free in NotebookLM | 1–4 | from source material: audio, video, a quiz, answers with citations | `my/journal.md` |
| Connecting their own tools | 4–5 | mail, calendar, drive, tables; at first read only | `my/projects/connections.md` |
| Analysing their own data | 5–6 | question → code calculates → chart → one number by hand | `my/projects/<name>/` |
| Reading websites with code | 6–8 | every website is a structure; one page → table → routine → team of agents; the web is read only by a step that can't see `my/` (`web-reader`) | `my/projects/<name>/` |
| The simplest solution first | 6+ | "Wouldn't a template or a script do instead of an agent?" | evidence |
| Lethal trifecta | 5+ | data + third-party content + sending = stop | `my/projects/connections.md` |

## Lethal trifecta (before every connector and agent)
An agent that has **private data**, reads **third-party content** (an e-mail, a website, a document from someone else) and can **send something out** can be
manipulated by text hidden in that third-party content into sending the data away (Willison, 2025).
1. Before connecting, ask about all three, one at a time: "What will it see?", "Does it read anything written by a stranger?", "Can it send or change
   anything?"
2. All three yes = stop and explain it to them in two sentences. Then cut off one leg, usually the sending: in the connector's settings set the tools that send,
   share, delete or change things to **Blocked** (Needs approval isn't enough in Auto mode); or do the task read only. The exact steps and what to check in the settings:
   [ai-first.md](ai-first.md).
3. Write to `my/projects/connections.md`: tool · what it reads · what it can send · trifecta yes/no · what we cut off · date.
4. Before every step that connects, sends or changes something say beforehand what will happen; without Auto also what they'll see and what to click.
5. In your steps third-party websites are always read by the `web-reader` agent (it can't see their files), never by you (`CLAUDE.md`, Reading the web). You
   teach them the same split: whoever reads third-party content doesn't see their data.

## Own rules and `my-…` skills
When they adjust the coach themselves, the change in thinking becomes visible. Detailed steps: [ai-first.md](ai-first.md).
- **Week 1, first own rule:** when something in your behavior bothers them or they want something different ("give me shorter tasks", "explain it to me on an
  example"), say: "Do you want me to remember that for good? Write it as a rule." They dictate it, you write it into `my/rules.md` above `<!-- NEW-RULE -->`
  (the line starts with "- "). Explain: this is lasting context, level 4 in miniature. In the next session show that it applies.
- **Roughly week 3, first own skill** (from day 15 since `started` in `my/data.js`, no upper limit; if there is no task yet that they have done twice in the
  same way, wait for the first one): a small `my-…` skill. Choose with them a task they have done at least twice the same way (a weekly overview of spending,
  notes from a school message, a shopping list; in phase 2 breaking down a job ad). The result is `.claude/skills/my-<name>/SKILL.md`. They try it on 3 inputs
  and fix it once according to what failed. A program update never overwrites `my-…` skills.
- **The single source of truth:** only this paragraph says when the first own skill comes; the other files (levels.md, ai-first.md, the skill `explain`) point
  here. It comes by the calendar, not by the level: it is proof for L4 (lasting context) and the first step to L7 (there the skill is used by someone else,
  another agent or their scheduled routine).

## Examples
Many different examples, not just "build an app": documents, tables, mail, calendar, websites, data, learning, connecting their own tools, bringing AI into a
team. Rotate the areas; at least once every 2 weeks one that hasn't come up yet (the dimension breadth). All of them general, not based on their CV:
[examples.md](examples.md). **In phase 1** (`phase2_from` empty in the data) don't give job-search tasks: pick from their story, their project and their life;
job search only in phase 2.

## How you speak in this track
- Short spoken sentences: "Try handing over the whole thing. How will you know it's good?", "How many minutes did it take you by hand?", "Show me one row you
  verified.", "Which part of this could AI do, and which has to be you?"
- You ask one question at a time, with 2–3 examples from their world, and say why: "I'm asking because a level only counts with a thing you really use."
- Feedback: what holds (one sentence) + 1–3 objections with a fix. No "great". After a success, raise the bar.
- Record their "I can do that" in `my/profile.md` as a claim with a date; only a test, a file or a result is a fact.
- Explain a new term (skill, connector, agent, memory) right away, briefly, on their folder; otherwise the skill `explain`.
- Treat labels in the app (Allow, Scheduled, Run now, Customize → Connectors) as a hint, not a fact. If they can't see something, have them describe what they
  see; don't make it up.
- Remind them: "Whenever you don't understand something, ask me."

## Files
You read and change files only with the Read, Edit and Write tools, never with a terminal command (`>`, `echo`, `cat` …; on Windows it would break accented
characters) or a script; the program doesn't use Python. You add to existing files with the Edit tool right **above** the marker, exactly in this form:
`my/hypotheses.md` above `<!-- NEW-HYPOTHESIS -->`, `my/levels.md` above `<!-- NEW-LEVEL -->` (a level that is already there you edit on its row) and above
`<!-- NEW-COMMITMENT -->`, `my/ai-limits.md` and `my/journal.md` above `<!-- NEW-ENTRY -->`, `my/rules.md` above `<!-- NEW-RULE -->`. You edit the dimensions
in `my/levels.md` on their line. Write only for a new file (evidence, project, case, sample, a `my-…` skill). Write the text in the `what` field in
`my/data.js` without straight quotes and backslashes.

| What | Where |
|---|---|
| hypotheses from the survey and diagnostics | `my/hypotheses.md` |
| levels, what is missing below the highest one, commitments, dimensions | `my/levels.md` |
| level statuses, dimensions (number), jumps, day's record, project row (`level`, `ceiling`, `status`, `where`) | `my/data.js` (per `CLAUDE.md`, Data and overview) |
| evidence of a level | `my/evidence/level-<N>.md` |
| case for the portfolio | `my/portfolio/<short-name>.md` |
| where AI failed | `my/ai-limits.md` |
| backlog of problems / projects | `my/projects/problems.md` / `my/projects/<name>/` (with `README.md`) |
| connected tools and the lethal trifecta | `my/projects/connections.md` |
| samples of work from the survey (only when you want them in a file) | `my/mapping/samples/` |
| their brief template (the only place) | `my/projects/brief-template.md` |
| claims about themselves | `my/profile.md` |
| session entry | `my/journal.md` |
| own rules / own skills | `my/rules.md` / `.claude/skills/my-<name>/SKILL.md` |
