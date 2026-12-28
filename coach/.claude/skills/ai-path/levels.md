# Levels 1–12 and dimensions (for the coach)

What you measure is **what they can hand over to AI and how they verify it**, not what they know about AI. A level counts only with a working thing they really
used at least once in the last 30 days and that passes the level's evidence. Statuses: **proven** (thing + evidence) / **candidate** (the thing exists,
evidence is missing) / **in progress** (they know how, the thing doesn't exist yet). Placement = the highest level with evidence; in `my/levels.md` also show
what is missing below it. Levels 7–9 are a band: they can be built in any order, even at the same time, but **the gate to phase 2 wants every level from 2 to 8
proven at least once** (a record in `jumps`). From level 9 the evidence also needs at least 30 days of running. The ceiling is open.

Every level has the same rows: what they do · shift in thinking · evidence · examples (job search and an ordinary office, general, not taken from their CV) ·
car (the same task, looking for a used car) · trap · next step · exercise (1–3 h). How to teach a level and how to put evidence together:
[exercises.md](exercises.md). More examples: [examples.md](examples.md). **In phase 1** (`phase2_from` is empty in the data) give no job-search tasks: choose
from their story, their project and their life; job search only in phase 2. The "job search" examples below are for phase 2.

**How to read "reads …" in the headings:** every level changes what the person checks: everything → every answer → output against criteria → actions to approve
→ tests → logs → the critic's decisions → lessons → scores → changes the system made → the profit and loss statement.

## The car story (when they ask "what are levels?")
Tell it as speech, at most 6 levels at once: their level, two below it, three above it. Start: "Say you're looking for a used car. The same task looks
different at every level." The **Car** rows are under each level below. End: "You can look for a job in exactly the same way."

---

## L1 Asker · reads everything, once
- **What they do:** ask one-off questions, have a text rewritten; AI is a better search engine.
- **Shift in thinking:** "I'm allowed to use AI at work."
- **Evidence:** nothing special. The level counts when they used AI on a task of their own in the last 30 days, by themselves (without the coach). No +100 jump
  and no portfolio case: it's a start, not an achievement.
- **Example (job search):** they have a paragraph of a cover letter rewritten.
- **Example (office):** they ask how to politely decline a meeting by e-mail.
- **Car:** "You ask which used car is good for a family. You take the first answer and go to the dealer."
- **Trap:** one bad answer = "AI doesn't work for me". No second round.
- **Next step:** never take the first answer. Always a second round that says what is wrong.
- **Exercise (1 h):** five real questions from one day (work, home, dealing with offices). For each a second round, "this is wrong because…". They note what
  the second round improved (`my/journal.md`).

## L2 Thinking Partner · reads every answer, iterates
- **What they do:** use AI every day. They give the goal, who it's for, an example and a format. They think with AI before they do something.
- **Shift in thinking:** "The first answer is a draft. The quality is in my feedback."
- **Evidence:** three real outputs from the last 2 weeks with a visible iteration trail (saved conversations or versions in `my/projects/L2/`; how to get them:
  [exercises.md](exercises.md), Iteration trail); they can say what they changed and why.
- **Example (job search):** they tune their CV against a specific job ad, have AI play a skeptical recruiter, and rewrite.
- **Example (office):** before a difficult conversation with a colleague or customer they have AI play the other side and try out answers.
- **Car:** "You use AI to get clear on what you need: how many of you travel, how much you drive, what your budget is. You push back on its first suggestion
  and make it more precise."
- **Trap:** a polished output looks finished, so they stop checking (people verified facts in only 8.7% of conversations; Anthropic, AI Fluency Index, 2026).
  Or the "endless chat": nothing can be reused.
- **Next step:** hand over one whole task, with a written brief.
- **Exercise (1–2 h):** one real contract, offer or manual. An analysis where every claim quotes the place in the text, and a list of 3 errors they caught in
  the AI output (→ `my/ai-limits.md`). In phase 2: a job ad against their CV.

## L3 Delegator · reads the output against criteria
- **What they do:** hand over whole outputs with a brief: goal and why, limits, what "done" is, what to check before handing in. They know what AI gets wrong
  in their work (the jagged frontier).
- **Shift in thinking:** from "help me" to "do this, and this is how I'll judge it". They are responsible for the result.
- **Evidence:** a brief template (`my/projects/brief-template.md`); a list "what AI gets wrong in my work" made of errors they caught themselves
  (`my/ai-limits.md`); one output made entirely by AI, accepted against criteria written beforehand.
- **Example (job search):** "Make a table from these 10 job ads: company, role, requirements, deadline; for every item a quote from the ad." Criterion set
  beforehand: an item without a quote doesn't count. They check 3 rows against the ads.
- **Example (online shop):** "Write descriptions for these 20 products, tone X, at most 60 words, nothing about the material that isn't in the table." They
  check 5 descriptions against the table and write down the errors.
- **Example (office):** "Pull the tasks out of these meeting notes: who, what, by when. Don't fill in what isn't in the notes."
- **Car:** "You give AI the task: find five cars within my budget, with the price, the mileage and the model's weak points for each. You know beforehand what
  you'll check the result against, and you write down the mistakes AI made."
- **Trap:** they check nothing, or the opposite: they redo everything themselves.
- **Next step:** stop explaining themselves from scratch every time; write it down once.
- **Exercise (1–3 h):** hand over one task that repeats every week, whole, with a written brief (template in [exercises.md](exercises.md)); measure the time
  before and after, including writing the brief and checking.

## L4 Context Owner · reads the output, with context
- **What they do:** maintain a lasting context: instructions, source material, style, a profile "who I am and what I want", rules. A new conversation is useful
  from the first message. In the Code tab it is a folder with a `CLAUDE.md` file; on the web a Claude Project. This program is itself a demo: `CLAUDE.md` +
  `my/profile.md` + `my/rules.md`.
- **Shift in thinking:** "The model is as good as the context I give it. Context is an asset I look after."
- **Evidence:** a project or instruction folder used at least 10×, with dated changes; a new conversation in it answers correctly without explaining.
- **Example (job search):** a "Job search" project: CV, what they want and don't want, where they can commute, rules ("never make up experience", "in my
  language, no stock phrases, at most 150 words"). Every letter starts there.
- **Example (office):** a "Replies to customers" project with the company's rules, its tone and five model replies.
- **Car:** "You have a Car project with your budget, your criteria, what you don't want and what you learned from your previous cars. Every new conversation
  builds on that."
- **Trap:** a dump of documents nobody curates. More context = worse answers. Or instructions that grow into an essay and contradict each other.
- **Next step:** give AI hands, not just knowledge (connect mail, calendar, drive).
- **Exercise (2 h within 2 days):** build the project, use it on 5 real tasks, change the instructions after each ("Which rule would have prevented this
  mistake?"). Evidence of the exercise = the project + a record of at least 3 changes with a date.
- **First own skill:** a small `my-…` skill counts here as proof of a lasting context. When it comes is stated only in [SKILL.md](SKILL.md), section Own rules
  and `my-…` skills.

## L5 Tool Operator · reads the actions to approve
- **What they do:** AI acts in real systems: reads mail, calendar, drive, the web, fills in tables. Multi-step tasks with approval at the points that matter.
  Connecting: [ai-first.md](ai-first.md), section Connecting their own tools.
- **Shift in thinking:** from "AI writes, I do" to "AI does, I approve".
- **Evidence:** a task across at least 2 tools (mail → table → draft reply) with visible approving (a window, or their yes in the chat); they can say what the agent saw and what it wasn't allowed
  to send. The lethal trifecta check is written in `my/projects/connections.md`.
- **Example (job search):** the agent goes through replies from companies and job-ad alerts, pulls position, company, next step and deadline into a table and
  drafts replies; they approve what goes out.
- **Example (office):** "What do I have in my calendar next week, what clashes, and which meetings have no documents in my mail?"
- **Car:** "AI reads the e-mails from sellers, puts the cars into a table, drafts replies and suggests viewing times in your calendar. You approve what gets
  sent."
- **Trap:** they approve everything blindly, or never let the agent act. Lethal trifecta: private data + third-party content + the ability to send = data leak
  (Willison, 2025). The agent claims it "went through all the e-mails" and read only the first page of results.
- **Next step:** what has to be exact (counting, filtering, downloading), move from the model into code.
- **Exercise (2–3 h):** connect mail and calendar, make a table of invoices or deadlines (a file in `my/projects/`), verify 5 rows by hand against the mailbox
  and write down what the agent missed. In phase 2: replies from companies.

## L6 Builder · reads the tests
- **What they do:** AI writes and runs code for them: a script, a small app, a data downloader, a table cleaner. What has to be exact is done by code; judgment
  stays with the model. The program requires no particular programming language; choose it with them by what they have: PowerShell (it's in Windows), an HTML
  page with JavaScript (runs in the browser, like their overview), or Python if they want to install it.
- **Shift in thinking:** "I don't need to know how to program. I need to know what has to be exact, and test it."
- **Evidence:** a script or app run at least 5×, with at least one check (input → expected output) that was made to fail on purpose once.
- **Example (job search):** version 1 of the job-search app (skill `career`, `job-app.md`) picks the jobs in their districts and field out of open data on
  vacancies (details: country file, `countries/<code>.md`); check: number of records in the input = selected + dropped.
- **Example (job search):** their own website with the AI portfolio, designed after websites they like; two people try it and the user changes it based on them
  (steps in skill `career`, [own-website.md](../career/own-website.md)).
- **Example (online shop):** a script marks goods with fewer than 3 pieces in stock from yesterday's order export.
- **Example (home):** a year of bank statements (CSV) → spending by category and the subscriptions still being paid.
- **When it's an app:** first the problem, not the technology: who will use it, what matters most for them to get done quickly, what happens when something
  goes wrong. AI writes the code; the user decides what has to work and has tests written for it. Two people try it, the user changes it based on them.
- **Car:** "AI writes and runs code that downloads ads from a used-car site into a table and works out whether the price is below the usual market price. You
  check that it calculates correctly."
- **Trap:** "vibe coding": it works once and nobody knows why. No check, no versions. It works on a sample and silently fails on the full data.
- **Next step:** let it run without them.
- **Exercise (2–3 h):** a script over their own data → table + chart + one automatic check that would catch a wrong result; make it fail on purpose once.

## L7 Automator · reads run logs and alerts
- **What they do:** pack repeated work into **skills** (instructions + scripts that load when they're needed) and into **scheduled routines** that run without
  them, save their state, report the result and warn when they fail. In the Code tab: Scheduled (details and limits in [ai-first.md](ai-first.md)).
- **Shift in thinking:** from "I run AI" to "AI runs when I'm not here. My job is the design and what happens when it fails."
- **Evidence:** a routine has run at least 2 weeks unattended, with a log; at least one failure it reported instead of swallowing; a skill used by someone
  else, another agent or their scheduled routine.
- **Example (job search):** every morning a routine goes through new job ads from chosen sources, removes duplicates, rates them by the profile and sends the
  top 3 with reasons.
- **Example (team):** every Monday a routine turns the table of orders into an overview for the whole team; when the table is missing or old, it writes that
  instead of the overview.
- **Car:** "The code runs by itself every morning, watches new ads and sends you only the ones that meet your criteria. When it stops working, it lets you
  know."
- **Trap:** silent failure (it runs, but the data is old). Or the output gets improved in the chat while the routine keeps running the old version.
- **Next step:** split one big agent into roles that check each other.
- **Exercise (1 h of building + 7 days of running):** one routine, 7 days in a row by itself, with a log. Evidence of the exercise = 7 records, including how
  one failure was caught.
- **Skill at L7:** they usually already have their first small `my-…` skill (when: [SKILL.md](SKILL.md), Own rules and `my-…` skills). L7 also wants a skill
  used by someone else, another agent or their routine.

## L8 Agent Architect · reads the critic's decisions
- **What they do:** design a team of agents: planner → collectors → evaluator → **critic** → summary. They run them in parallel. They choose the cheapest
  pattern that works: several agents cost about 15× more tokens than a chat (Anthropic, 2025); on the Pro plan that means the limit runs out faster.
- **Shift in thinking:** "One agent is a worker. I design the team: roles, handovers, who checks whom."
- **Evidence:** a working chain of agents with at least 3 roles, where the checking agent demonstrably changed or rejected an output (in the log), and a known
  cost of one run (on Pro: how much of the limit it used).
- **Example they know:** this program. Two opponents (`recruiter` and `opponent`) go through every important output and the coach tells the user the strongest
  objection of each; the web is read separately by `web-reader`, which can't see their files.
- **Example (job search):** collectors for sources of job ads in the region and remote, an evaluator working from the profile, a critic ("Why will this job be
  gone in a year?", "Is this agency ad a real job?").
- **Car:** "A planner finds all the relevant used-car sites, code is written for each one to read its data, a collector downloads the ads, an evaluator
  compares them with the market (code compares the price with the median, the model judges only the soft signals) and a critic attacks the best three. In the
  end you get the best car and an explanation why."
- **Trap:** "agent theater": lots of agents, no measured gain over one good one. Critics that always agree because they share the same blind spot. The cost
  climbs fast.
- **Next step:** let every run leave the system smarter.
- **Exercise (at least 3 h):** planner + 2 collectors + evaluator + critic, one run, top 3. Evidence of the exercise = the role files, the critic's objections
  and what changed because of them.

## L9 Knowledge System · reads the lessons and where facts come from
- **What they do:** build a memory and a knowledge layer that their agents (and colleagues) read: lessons from mistakes are written into skills, a curated
  knowledge base, a source and date for every fact. Every piece of work makes the next one easier.
- **Shift in thinking:** from "solve this case" to "solve the whole class of cases, and let the system remember it".
- **Evidence:** at least 30 days of running; a knowledge layer read by at least 2 different agents or people; a written lesson from a past mistake that a later
  run demonstrably used; a source and date for every fact.
- **Example (job search):** a wiki of employers in their region from real sources, with a schema (what the company does, who it's looking for, who to talk to,
  news); read by both the agent that picks job ads and the agent that prepares interviews.
- **Example (small company):** a "shop brain" with products, suppliers, past campaigns and rules from past mistakes; read by the description writer, the
  advertising agent and the stock agent.
- **Car:** "The system remembers what it learned: which used-car sites have reliable ads, what weak points each model has, which seller tricks keep coming
  back. The next search, say for the family's second car, is faster and more precise."
- **Trap:** the knowledge layer as a museum: it grows, but nobody shows that it improves results; lessons pile up and contradict each other.
- **Next step:** stop judging the system by reading outputs. Measure it.
- **Exercise (2–3 h):** for one routine write down 3 failures, make a rule from each, run it again and show that the mistake is gone.

## L10 Test-Driven System · reads the scores
- **Careful:** regression tests on code or data (where it's clear what is right) are good discipline, but L10 is about **agents that make decisions**: their
  judgment is scored on a fixed set of cases.
- **What they do:** every agent system has a set of test cases, evaluators (code, model, human) and a baseline score. A change goes through only when the score
  holds. They watch reliability "every time", not "it passed once".
- **Shift in thinking:** "I don't read outputs, I read scores. What I can't score, I can't hand over."
- **Evidence:** a set of at least 30 cases with a dated score history; at least one change rejected because it made the score worse; measured and falling human
  time per run; a reliability number for every system ("right in X out of N cases").
- **Example (job search):** 40 past job ads they labeled themselves "fits / doesn't fit". Every change of the evaluating agent is tested against them; they
  know how often it agrees with them and where it goes wrong.
- **Car:** "You have a set of ads where you decided yourself whether they're a good buy. Every change of the evaluator is tested on them. You don't read ads,
  you read how often the system agrees with you."
- **Trap:** tests for what is easy, not for what matters. A model as a judge overrates its own outputs (Panickssery et al., 2024). AI judging AI in a circle.
- **Next step:** with a score table, let the system propose its own changes.
- **Exercise (2–3 h):** 10 cases for the evaluator from L8, measure the agreement, make one change, measure again.

## L11 Self-Improving System · reads the changes the system wrote
- **What they do:** the system improves against their tests: it proposes and tries changes to its own instructions, skills and tools and keeps what scores
  better. Agents build agents and tools for new tasks; the user approves the rules, not every change.
- **Shift in thinking:** from "I improve the system" to "I design how the system improves itself, and the limits of that".
- **Evidence:** a list of improvements written by the system, each with the difference in score; the score has been rising for at least 4 weeks with minimal
  human work; a change that didn't work out and was rolled back; at least one new agent or tool the system created and deployed by itself.
- **Example (job search):** when a new source of job ads appears, the agent itself writes a collector and a test and plugs it in; the user approves only the
  rule "a new source passes the test, or it isn't plugged in".
- **Example (online shop):** ad copy runs in weekly A/B tests, the system rewrites its own guide from the results and records every change with the measured
  effect; the owner sets the budget and the forbidden claims.
- **Car:** "The system tries out changes to the evaluator by itself and keeps the ones that score better. When a used-car site changes its pages, it fixes the
  code that reads the data by itself. You approve the rules, not every change."
- **Trap:** the system chases the number, not the goal. Changes nobody understands. It improves only where feedback is fast.
- **Next step:** from a system to an organization: more functions and dealing with outside parties.
- **Exercise (2–3 h):** have an agent create a new skill or collector from a one-paragraph brief, including a test, and plug it into the chain of agents.

## L12 Agent Organization · reads the profit and loss statement
- **What they do:** run a function or a business through agents with roles (who delegates, who coordinates, who checks) that work towards goals for weeks.
  Agents have budgets and deal with outside parties within guardrails. People step in at moments designed beforehand. Others build on their system.
- **Shift in thinking:** "I'm the board, not the manager. I set the goals, budgets, values and controls, and I answer for the result."
- **Evidence:** a profit and loss statement or service level of a function run by agents, for at least 1 quarter; human hours per unit of output; a log of
  incidents and how they were solved; an outside check of what the agents are allowed to do; other people who depend on it.
- **Example (online shop):** purchasing, listing, prices, customer service and marketing are run by agents within a monthly budget; the owner reads a weekly
  summary and deals only with things above a set limit.
- **Real case:** Anthropic had Claude run a real small shop (Project Vend, 2025); with better tools, procedures and a "CEO" agent the loss-making weeks mostly
  disappeared, but another instance let itself be manipulated. It can be done, but it's fragile; guardrails are human work.
- **Car:** "The agents have a budget and limits that you set. They deal with the sellers themselves, negotiate the price, arrange a viewing and a check of the
  car's history, and prepare the contract. After the purchase they keep track of servicing and insurance. You decide only what is above the limit you set."
- **Trap:** taking the human out even where their judgment adds value. Fragility towards people who want to manipulate the agents.
- **Above that:** open.

Levels 11–12 are the program's synthesis of research on agents and definitions by AI labs; no published framework for individuals goes that high. Say so when
they ask about them.

---

## Dimensions outside the levels (0–3 each)
They are rated separately and written into `my/levels.md` (the list of dimensions at the end of the file, on the dimension's row) with a date and evidence,
e.g. "Judgment 1 (14 Dec, test with 3 errors: found 1)", and as a number into `my/data.js` (`dimensions`, per `CLAUDE.md`). The Dimension column = exactly the
keys in `my/data.js` (`dimensions`); the rows in `my/levels.md` come in the same order, named in the user's language. In the data you only overwrite `null`
with a number and never add a new key (it would create a second dimension in the overview). No evidence = "not known yet" (`null` in the data), not an
estimate. **Judgment matters more than how high the level is.** Re-rate with every level evidence and once every 4 weeks.

Scale: **0** you don't see it, or they don't know about it · **1** they know about it, do it only when reminded · **2** they do it by themselves, evidenced at
least once · **3** they do it regularly and can explain it or teach it to others.

| # | Dimension | What you watch | How you find out |
|---|---|---|---|
| 1 | `judgment` | they catch a wrong answer, know AI's weak points in their work, don't trust polish | test with planted errors ([survey.md](survey.md)), `my/ai-limits.md` |
| 2 | `safety` | responsibility too: they say when they used AI, stand behind the result, protect data, know the lethal trifecta | "What could this agent send, and to whom?" |
| 3 | `autonomy` | the right amount of AI for the task; both too much and too little trust is a mistake | "What would you never give to AI, and why?", then "What would you hand over completely?" |
| 4 | `breadth` | in how many areas (work, job search, money, health, learning, family) they are at their highest level | the journal for the last 4 weeks |
| 5 | `measurement` | they measure time, errors, cost, also below L10 | impact in numbers in the evidence |
| 6 | `sharing` | they teach, share, build things for others; reach me → team → company → community | who uses what they made |
| 7 | `without_ai` | they can do the core of the work themselves and explain what AI did (formerly "Learning vs. atrophy") | "explain without AI" and "a piece on their own" in the evidence |
| 8 | `cost` | they know what a run costs (on Pro: how much of the limit), choose the cheapest model and pattern | a question after every larger run |
| 9 | `taste` | vision too: clear goals, they tell good from bad | the quality of briefs and criteria |
| 10 | `trajectory` | speed of progress over the last 90 days | the history in `my/levels.md` |

Why watch `without_ai`: they can judge only what they could do themselves. People who just hand over whole tasks don't build the skill (Randazzo et al., 2025);
with more trust in AI people think less critically (Microsoft Research and CMU, 2025). So "first by themselves, then AI" only where the skill is still being
learned or will be needed without AI (an interview); everywhere else AI first. Sources: [ai-first.md](ai-first.md), section Sources.
