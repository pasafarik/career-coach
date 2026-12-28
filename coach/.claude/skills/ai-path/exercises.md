# Exercises: a level in three steps, what fits into a session, iteration trail, evidence template

Every level is taught the same way: **1. a demo on their data → 2. the same with hints → 3. on their own on a different task**, then the level's exercise (1–3
h) and evidence. Guidance decreases as they grow. "On their own" means without the coach's hints, with AI. In steps 2 and 3 you are only the AI: they write the
brief, you carry it out literally and improve nothing ([SKILL.md](SKILL.md), Learning a level in three steps); or they work in a chat on claude.ai and paste
the result here. Everything on their real tasks; when they have none at hand, take an example from [examples.md](examples.md).

## What fits into a session
| Time | What fits |
|---|---|
| 1 hour | one or two of the level's three steps; a mini-task from [survey.md](survey.md) and verification; evidence of a level ([SKILL.md](SKILL.md), Evidence of a level) |
| 2–3 hours | the level's whole exercise from [levels.md](levels.md); building (project, connection, script, routine) |

## Levels 1–8: three steps
For each level: what you do (1), what they do with hints (2), a different task on their own (3), and "a piece on their own" for the evidence. Hints are one
question per message: when there are several, wait for the answer before the next one.

### L1 → L2: a second round and feedback
1. **Demo:** take a real question of theirs from today (an e-mail, a recipe, a question for an office). Answer it briefly like an ordinary chat, then show a
   second round: "This is too long and X is missing. Cut it to three sentences and add X." Show the difference.
2. **With hints:** they ask their own question (you answer like an ordinary chat). Hints: "What bothers you about the answer? Tell the AI in one sentence."
   Then: "Did you tell it who it's for and what form you want it in?"
3. **On their own:** a different area (home ↔ hobby ↔ office; in phase 2 also job search). At the end, the four questions.
- **L2 further on:** goal, who it's for, example, format; AI as a skeptical reader of their e-mail or application (in phase 2 a recruiter); save three outputs
  over 2 weeks, with the iteration trail too, in `my/projects/L2/`: they paste the text of the conversation into a message, you save it with the Write tool to
  `my/projects/L2/trail-<date>.md` (steps below, Iteration trail). Save right after every output, not just before the evidence: in 2 weeks they may not find
  the conversation any more.
- **A piece on their own (L2):** they write the first version of one paragraph themselves and only then does AI improve it; or, without AI, they find one error
  in an AI output and say why it's wrong.

### L3: a whole task with a brief
The brief template. Their version is in one place only, `my/projects/brief-template.md`: at the first demo save it there with the Write tool, in their language
(when the file doesn't exist yet); after that make their changes only there. The skill `explain` (the Brief card) refers to it.
```
Goal and why:
Source material (what you have available):
Output (form, length, language):
Limits (what you must not do, such as make up data that isn't in the source material):
It is done when (criteria):
Before you hand it in, check:
```
1. **Demo:** write a brief for their recurring task (such as a table of 10 holiday or appliance offers with quotes; in phase 2 of job ads), carry it out and
   check 3 rows against the source with them. Write AI's mistakes into `my/ai-limits.md`.
2. **With hints:** they write a brief for a different task; you ask only about the empty fields of the template ("How will you know it's done?"). Then you
   carry out their brief literally, as the AI.
3. **On their own:** a task from a different area (tasks from meeting notes, a summary of a long policy, a meal plan for the week). They measure the time
   before and after.
- **A piece on their own:** they check 5 items against the source by hand; they write one "done" criterion without AI.

### L4: lasting context
1. **Demo:** show them this program: `CLAUDE.md` and `my/profile.md` are lasting context. Have them open a new session in <Folder> and ask about their goal.
   The answer comes without explaining, because the new session reads it from the files. Then they come back here and tell you what they saw.
2. **With hints:** they build their own context for one topic (home, family, a hobby; in phase 2 job search): either a Project on claude.ai, or a new folder
   with a `CLAUDE.md` file that they choose as the session folder in the Code tab. Hints: "What do you keep explaining to AI over and over?" Then: "Which rule
   would have prevented the last bad answer?"
3. **On their own:** 5 real tasks in 2 days; after each one change to the instructions, with a date.
- **A piece on their own:** without AI they explain which rule fixes which mistake, and write one rule themselves.
- A small version of the same: their first own rule in `my/rules.md` and first own `my-…` skill (when: [SKILL.md](SKILL.md), Own rules and `my-…` skills;
  steps: [ai-first.md](ai-first.md)).

### L5: AI acts in their tools
Before the first connection, the lethal trifecta check ([SKILL.md](SKILL.md)) and a note in `my/projects/connections.md`.
1. **Demo:** after connecting mail (steps in [ai-first.md](ai-first.md)) do a read-only task from their life: "Find the e-mails from school (or from offices,
   from online shops) from the last 30 days and put them in a table: who from, what it's about, next step, deadline." In phase 2, for instance, replies from
   companies: company, position, next step. The table is a file in `my/projects/<name>/`; they open it in Excel. They verify two rows against the mailbox.
2. **With hints:** the calendar: "What do I have next week, what clashes, where is there no time for travel?" Hints: which period, what output, what AI must
   not do (send nothing, change nothing).
3. **On their own:** a task across tools: mail → table → draft reply. They approve or correct the draft; nothing goes out without their click.
- **A piece on their own:** they verify 5 rows by hand against the mailbox and write down what the agent missed; without AI they say what the agent saw and
  what it wasn't allowed to send.

### L6: code does what has to be exact
Choose the language with them (PowerShell on Windows, HTML with JavaScript in the browser, or Python if they want it); the program requires none of these.
Scripts and data go into `my/projects/<name>/`. On Windows the script must read and write in UTF-8, otherwise it breaks accented characters; that's a good
first check.
1. **Demo:** on their data (bank statement in CSV, household spending, in phase 2 the table of applications or open data on vacancies) have AI write and run
   code: table + chart + one check (such as number of rows in the input = total in the output). Then break the check on purpose (delete one input row) and show
   that it fails. Open data on vacancies: country file (`countries/<code>.md`).
2. **With hints:** they want a change (a different filter, a different period) and add a second check. Hints: "What has to be exact?" Then: "How would you know
   the result is wrong?"
3. **On their own:** different data (a table from a web page → CSV, an export from an online shop, attendance records). They run it at least 5×.
- **An app instead of a script:** first three questions (who will use it, what they have to get done in it quickly, what happens when something goes wrong),
  then code from AI, a test for the most important thing and two people who try it; one change based on them.
- **A piece on their own:** they work out one number from the chart by hand in Excel; without AI they explain what the check guards.

### L7: it runs without them
In the Code tab there is usually Scheduled (treat labels as a hint; if they can't see something, have them describe what they see). A local scheduled task runs
only when the app is open and the computer is awake; the app makes up for missed runs with a single run (details and source in [ai-first.md](ai-first.md)).
Check in the app with them whether they have it on their plan.
1. **Demo:** set up one routine with them over their script from L6 (such as watching a price or a weekly overview of spending). The routine writes a log to
   `my/projects/<name>/log.md` (date, what it found, error yes/no) and when it fails it clearly writes "FAILED: why" instead of the result. Right after
   creating it (permission mode Manual), run it once by hand together (the button is usually Run now) and go through the permission prompts.
2. **With hints:** they design the second routine. Hints: "Where does it remember what it has already seen?" Then: "What if the source doesn't work?" Then:
   "How will you find out that it failed?"
3. **On their own:** the routine runs for 7 days; they read the log for a minute a day. If nothing fails, rename the input file on purpose one day and verify
   that it reports the failure.
- **A piece on their own:** without AI they find a failure in the log and say the cause. The level evidence also needs: 2 weeks unattended and a skill used by
  someone else, another agent or their scheduled routine.

### L8: a team of agents with a critic
1. **Demo:** show them what happens with their level evidence: output → `recruiter` and `opponent` in parallel → you tell them the strongest objection of each.
   And `web-reader`, which reads the web and can't see their files. That is a small team of agents. Then design their team with them on paper (the file
   `my/projects/<name>/design.md`): roles, what each one gets and returns (a file), who checks whom, what is calculated by code and what is judged by the
   model.
2. **With hints:** they build planner + 2 collectors + evaluator + critic (car, holiday, a bigger purchase; in phase 2 job search). The collectors only read
   the web and can't see their files (like `web-reader`). Hints: "What makes the critic reject something?" Then: "What if they all agree?"
3. **On their own:** one run, top 3; they write down the critic's objections, what changed because of them, and how much of the limit the run used.
- **A piece on their own:** first they rank the top 3 themselves without AI and then compare it with the team's result.

## Levels 9–12 (shortened)
The same three steps; exercise and evidence in [levels.md](levels.md).
- **L9:** demo = turn one mistake from `my/ai-limits.md` into a rule in a skill and show that the next run doesn't make it; with hints = a knowledge file with
  a source and date for every fact; on their own = a second agent or a person reads the same.
- **L10:** demo = 10 cases they labeled themselves, and how well the evaluator agrees with them; with hints = one change and a new measurement; on their own =
  the set grows towards 30 cases, score history with dates.
- **L11:** demo = an agent creates a new collector with a test from a one-paragraph brief; with hints = rules for when it may deploy a change by itself; on
  their own = 4 weeks of records of changes with scores.
- **L12:** only when they have a real function for it (a job, a business); guardrails, a budget, an incident log.

## Iteration trail: how to get it (L2 and wherever the evidence wants a trail)
You can't see their chats on claude.ai or anywhere else, only the files in this folder. So they bring the trail:
1. **They paste the text of the conversation into a message:** they open the conversation where the output was made, select with the mouse the text from their
   first brief to the last version, copy it (Ctrl + C, on a Mac Cmd + C) and paste it to you in a message (Ctrl + V, Cmd + V). A long conversation can come in
   two or three messages.
2. **You save it with the Write tool** to a new file `my/projects/L<N>/trail-<date>.md` (date YYYY-MM-DD; a second trail on the same day `trail-<date>-2.md`,
   never Write to an existing file). At the top `# Iteration trail: <output>`, where it comes from (claude.ai, another chat) and the date; below it the pasted
   text unchanged; at the end "What I changed and why" in their words (one to three sentences, they dictate it).
3. **They iterated here with you** (steps 2 and 3, when you are only the AI): they copy nothing; you save the trail in the same session, their briefs and
   feedback word for word, your answers shortened.

Instead of a conversation, versions of the document (v1, v2…) saved in the same folder are enough.

## Evidence template: `my/evidence/level-<N>.md`
Write it in the user's language. Part A ([SKILL.md](SKILL.md), Evidence of a level) fills in everything up to and including the Safety section; part B the
Opponents and Result sections. "How it was made" is the process trail; Safety is the lethal trifecta check. What they decided not to fix also goes into
`my/profile.md` above `<!-- NEW-CONTRADICTION -->`.
```
# Evidence for level <N>: <name of the thing>
- Date:
- The thing and where it is (file, folder, link):
- Criteria of the level (the Evidence row in levels.md) → met / missing:
- Used (how many times, when last):

## Explained without AI (their words, dictated)
- What the thing does:
- Why this way:
- Where it can fail:
- Answers to the coach's two questions:

## A piece on their own (without AI)
- What they did and with what result:

## How it was made (written by the coach)
- Based on (iteration trails in my/projects/L<N>/, journal, my/ai-limits.md):
- How many times they iterated:
- What they questioned:
- What they verified and how:
- What AI got wrong (link to my/ai-limits.md):

## Impact in numbers
- Before (how it was measured):
- After, including the brief and checking (how it was measured):
- If there is no number: why, and what they would measure in a real job:

## Safety (from L5)
- Data / third-party content / sending → what we cut off:

## Opponents (date, model sonnet)
- The recruiter's strongest objection:
- The opponent's strongest objection:
- What we fixed:
- What they didn't fix and why (also into my/profile.md):

## Result
- Proven / candidate (what is missing and what evidence will decide):
- Portfolio case: my/portfolio/<short-name>.md
```
