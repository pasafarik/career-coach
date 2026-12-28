# Projects: how to choose one, how far to go and when to move to another

A level is not learned on exercises but on a project that is of some use to the user. A project grows level by level as long as it makes sense; then it is
finished and the next one starts. **The biggest project of the program is the job-search app;** it is built only in phase 2 (skill `career`, `job-app.md`),
after the first projects, on which they get used to it.

## Backlog of problems → `my/projects/problems.md`
Created in session 1 with the Write tool, filled throughout the program: whenever they say something cost them time, money or nerves, add a row (Edit right
above the marker). Fill in only what they said; the rest is "not asked yet". Problems from a former job too, only without the employer's data.
```
# Things I'm dealing with
The coach adds a new row at the end of the table; status and "how far" are changed in the row.

| Date | Problem | How often | What it costs (time, money, nerves) | How I dealt with it | How far it makes sense (level) | Status |
|---|---|---|---|---|---|---|
<!-- NEW-PROBLEM -->
```
Status: idea / chosen / done / paused (and why).

## Choosing a project (session 6, then every time the previous one has ended)
1. **First what they need.** Start with what attracted them most in session 4: "Of the things you're dealing with, which one would you like to have solved
   better?" and, after the answer, "What would that change for you?" Follow up until you know what they really need; the first sentence is usually a solution
   ("I want an app"), not a problem. Then remind them of 1–2 problems you know from their story that they haven't mentioned themselves. You **come up with**
   the project **together**: you say how it could be solved, they say whether it is of any use to them. Ask about the form too: "Where would you want to open
   it? On your phone, on your computer, should someone else see it too, or should it get in touch with you by itself?" ([what-ai-can-do.md](what-ai-can-do.md),
   Forms of the result) 2–3 candidates at most; only two in depth. **They don't know?** Show 3–4 examples from [examples.md](examples.md) as inspiration
   ("look, this is the kind of thing you can do") and ask right away: "Does any of them remind you of something you're dealing with too?" An example is not an
   assignment; you are looking for their problem.
2. **Assessing each candidate** (5 minutes, together, out loud). Answers yes / no / don't know; try to find out a "don't know" right away:

| Question | Why you ask | If not |
|---|---|---|
| Does it come back, or is it once but big? | otherwise the work doesn't pay off | do it straight away at level 3 and that's it |
| Does it cost time, money or nerves now, and how much? | without a "before" there will be nothing to show in the portfolio | more of a hobby; fine if they enjoy it |
| Can we get to the data? (a file, website, mail, appliance) Even when they do nothing? | **try it right away:** open one statement, one page | another problem, or another source; if they must paste it in by hand, say so: it can't alert them by itself, ceiling 6 |
| Can they tell by themselves that the result is right? | otherwise they have no way to verify | no: medication, legal advice, a field they don't know |
| What happens if AI gets it wrong? | money, health, other people's data | only as far as the user does the deciding |
| Isn't there already a finished app for it? | honesty: building something you can get for small change makes sense only for the learning | tell them; they decide |
| Will they be using it in a month? | a level counts only with a thing they use | another problem |

3. **Ceiling: how far it makes sense to take it.** Go through the levels and for each one ask: "What more would it do?" and, if there is something, "Would that
   be worth it to you?" The first level where the answer is "nothing" is above the ceiling.
   - 4: it comes back, so it pays to have the materials in one place. 5: the data are in the mail, calendar or on a drive. 6: something is computed, filtered
     or downloaded. 7: it changes by itself, even when they aren't looking. 8: a choice from many options from several places, where a mistake is expensive. 9:
     it comes back and should be smarter next time.
   - Usual ceilings (the program's experience, not a rule): repairing an appliance 3–4, meal plan 4–5, family chores 5–7, household money 6–7, a big purchase
     8, job search 9 and up.

   **If nothing comes up even after follow-up questions,** ask about three areas where almost everyone has something: money (do you know where it goes every
   month?), things around the house (can you find the warranty and the manual when something breaks?), food and shopping (how many times a week do you wonder
   what to cook?). Take the one where they say "yes, that annoys me"; the ceiling is usually 4–6.
4. **The user decides.** You give a recommendation and one reason. If they choose something you think won't work, say why and what would convince you; then go
   for it.
5. **Measure the "before":** what it costs now (stopwatch, number of mistakes, amount). Record an estimate as an estimate.
6. **Set it up:** a folder `my/projects/<name>/` with a `README.md` file (Write): the problem, why, the "before", the ceiling and why, what will be finished
   first, what it reads from and what it must not send. A row in `my/data.js` (`in_progress`, `ceiling`). In the backlog, status "chosen".

**Order of projects (a guide):** the first one levels 2–4, the second 5–6, the third 7–8. One project that can carry more is fine too. **Choose the third so
that it has the same shape as the later job search:** it collects from several places, compares, and a critic attacks the best results (a big purchase, a
holiday, children's camps and after-school activities, an energy supplier). What they learn on it carries over to the job search. No more than two projects in
progress at the same time.

## First project: four guided sessions (7–10)
More guidance than later: you show each step first, then they try it. In the journal `Topic: first-project-1` in session 7, up to `Topic: first-project-4` in
session 10.

| Session | Layer | What you do together | What they should take away |
|---|---|---|---|
| 7 | Brief and iteration | they write the first brief (for whom, what, how they'll know it's done); AI makes the first version; they send it back 2–3× with a specific comment; the result goes into a file | AI is a partner they lead; the first version is a draft; files are memory, the chat is not |
| 8 | Materials and web | AI works with their materials (a document, notes, a photo of a list); it finds on the web what the project needs, a link for every statement; they open two links and verify them | a statement without a link doesn't count; how to spot made-up information |
| 9 | Data and code | from the project's data AI writes and runs code: a table and a chart; they verify one number by hand; you run the code again | what must be exact is computed by code, not the model |
| 10 | A finished thing | finishing (a document, table, page in the browser); measure the "after"; project review (below) | the first thing they really use; in the journal `Topic: evaluation (next)`, even if the project continues |

- Not every project has all the layers; when there are no data, do the layer on a made-up sample and say so.
- In session 7 remind them of permissions (1 minute). In Auto mode: Claude works by itself and checks risky steps, but what is sent, published or deleted is always their
  decision, and when they don't understand what is happening, they ask you. Without Auto: always read what is about to happen before clicking Allow.
- At the end of every session: "What surprised you today?" and, after the answer, "What would you try by yourself now?" Offer the answer as their own small step until next time (`my/plan.md`).
  What you observe (how they write a
  brief, whether they send the result back, whether they verify) goes to `my/hypotheses.md`.
- If they want, turn the project into a portfolio case (`my/portfolio/_case-template.md`).

## Project review: continue, finish, pause
**When:** at the end of the first project, at every evaluation ([evaluation.md](evaluation.md)), after every proven level, and always when it hasn't moved
anywhere for two sessions in a row. Three minutes, out loud, with numbers.

| What you see | What you suggest |
|---|---|
| the next level would bring something they would really use | **continue**, the nearest step with a day |
| the next level would bring nothing, or maintenance would cost more than it saves | **ceiling:** finish (evidence, case, leave it running) and choose another problem |
| two sessions without progress and the reason is in the data or the source (the website can't be read, the appliance gives no data) | first another source; if there is none, a ceiling one level lower, or **pause** |
| the problem disappeared or stopped interesting them | **pause**: write down why; what they learned still counts |
| they enjoy the project but only keep improving the same thing over and over | say so: "You already know how to do this. The next level needs a different problem." |

Say it directly: "On this project you're at level 4, and going higher no longer makes sense. You'll learn level five better on …"
- **Carry-over:** a new project starts at the level they already master; they go through the lower floors quickly and by themselves (which also checks that it
  wasn't only about that one problem).
- **Entry:** `ceiling` and `status` in `my/data.js`, in the project's README the date and reason, in the backlog the status. Below the ceiling and continuing =
  `in_progress`; at the ceiling = `done` (with a short case, five lines are enough; offer it right away); `paused` only when the project has really stopped.
  Never mark a finished thing that is in use as paused. A paused project is not a failure; don't present it as a debt. For `done` and `paused` on a project
  with at least 4 sessions, write in the journal `Topic: evaluation (next)`.
