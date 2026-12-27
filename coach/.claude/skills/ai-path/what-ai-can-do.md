# What AI can do: levels on the user's own problems (sessions 3 and 4)

**Why:** before they choose what to build, let them see how far it can go, and on things they have dealt with themselves. A general lecture on levels changes
nothing; "this is how **your** car would be handled" does. Every session has at least one **live demo**: you really do something and the user verifies the
result.

## Preparation (silently, before you start)
- From the backlog `my/projects/problems.md` and from their story (`my/mapping/`) choose **2–3 of their problems**, each of a different kind: one that is
  one-off and big (buying a car, a repair, a holiday), one that keeps coming back (money, food, family chores), and possibly one that annoyed them at work.
- If there is almost nothing in the backlog, ask: "What have you dealt with in the last six months that took you more than one afternoon? A big purchase, say,
  something broken, paperwork for an office, where the money went, who does what at home."
- For each one, prepare what changes from level to level. Patterns below; not every problem makes sense all the way up, and tell them that too.

## Session 3: levels 1–6
It takes 30–45 minutes; use the rest of the hour for the second problem in depth, or the next topic.
1. **Intro in one sentence:** "AI has something like floors. The same problem is handled differently on each one: the higher you go, the more work you hand
   over and the more it matters how you check the result. I call the floors levels, from one
   to twelve." **And straight after it: "What you build won't just be chats."** Show them the forms of the result
   (table below), and for two or three of them ask: "Where would you want to have it? On your phone, on your computer, or should it get in touch with you by
   itself?"
2. **The first problem, level by level** (1 to 6). Two sentences for each: what you do and what AI does. After each one ask what they think would be one floor
   up; let them guess, it is the best way to understand it.
3. **Live (15 minutes):** do the same problem on **two levels** in a row, so that the difference shows:
   - L1: one question, the first answer;
   - L3: a whole brief with criteria (they write it with you), the result as a table, a link for every piece of data;
   - L6 only if they already have the data in a file: code computes what must be exact. Otherwise only describe it.

   In every demo: websites are read by the `web-reader` agent (`CLAUDE.md`, Reading the web). The user verifies two pieces of data and says which result they
   would use and why. Open at least one result **outside the chat** (a page in the browser, a spreadsheet).
4. **The second problem faster,** if there is time left: only two floors, where the jump is biggest. The user proposes, you add to it.
5. **Close:** "What surprised you?" and, after the answer, "Which of those steps could you do by yourself today?" Write the answers in the journal.

## Session 4: higher levels and tools
It takes 30–45 minutes; fill the hour with the next topic.
1. **One of their problems higher up (10 minutes).** In detail only 7 (runs by itself and gets in touch) and 8 (a team of agents and a critic). Levels 9 to 12
   together in three sentences: it remembers what it has learned; tests watch over it; it improves itself; agents with a budget. Say that they are far away and
   that few people can do them yet.
2. **Live (10–15 minutes): connecting and a critic in one.** Take the result from session 3 → save it as a table → run the `opponent` agent on it
   (`model: "sonnet"`) to find what isn't backed up. Say beforehand: "It's going to criticize the result AI made, not you." Show one objection and fix it
   together. This is level 8 on a small scale. Don't run the `recruiter` agent here, it assesses work for companies.
3. **Three tools that would help them right away** ([tools.md](tools.md)): what each can do, an example from their life, what it can be connected with. The
   rest of the map comes gradually during evaluations.
4. **Two or three examples for inspiration:** "Look, this is the kind of thing you can do. They're only examples, to give you an idea." They were built by
   people who are not programmers (verified 23 Dec 2026); choose the ones that suit the user:
   - a car logbook and fuel consumption as a small app in Claude (Allen Taylor, May 2026);
   - an overview of household expenses from bank and card statements (Michael Crist, March 2026);
   - a two-week meal plan with a shopping list (the Supper-Board project, date not given);
   - a website that advises which vegetables suit your location, area and time (a healthcare worker with no technical background, September 2026).

   For all of these examples: don't promise that they could do it in half an hour too. If they want a source, say you don't have the link here, and have the
   `web-reader` agent find it.
5. **And now the user:** "Those were other people's things. What do you need solved: what slows you down, annoys you or costs you money, at home or at work?"
   Follow up as in a conversation until you have their real problem: how often, what they do about it now, what would change if it disappeared. Don't offer
   them an example as a project; if they like one, ask what they would solve with it. Put everything in the backlog `my/projects/problems.md` and mark what
   attracts them most.

**Data in demos:** from a bank statement, the date, amount and merchant are enough; have them delete account numbers, people's names and messages to the payee
beforehand. From school messages they delete the names of other people's children and of teachers; if one stays in, say so and write only the role in the files. 20 rows are
enough for a demo. **"Is that safe?"** Three sentences: we're connecting nothing today (they already have a connector → say so, and that you aren't reading it); if we do one day, it reads and drafts and they press send; you'll go through
the settings together first. Links and details only when they ask.

## Forms of the result: everything they can build
Let it click that the result is not a chat but a thing they then use without it. Don't just say it in words, show one form right away.

| Form | Example | Where they open it | From level | Watch out |
|---|---|---|---|---|
| A table or document | expenses by category, a holiday plan | Excel, a file in the folder | 2–3 | |
| A page with an overview | a household overview of warranties and dates | browser on the computer | 4–6 | |
| An app on the phone | refueling and the car's fuel consumption | the Claude app, Artifacts; or a web page saved to the home screen | 6 | try saving data from the phone beforehand |
| A website anyone can open | a page about a hobby, a portfolio, an invitation | an address on the internet | 6 | published only with their consent, without personal data |
| A helper in mail and calendar | pulls out invoices, drafts a reply | their mail and calendar | 5 | the user does the sending |
| An alert | the price dropped, the warranty is ending | a pop-up on the computer, an event in the calendar | 7 | the computer must be on and the app running |
| A task that runs by itself | an overview of the week every Monday | a file or page waiting for them | 7 | the same |

## Patterns: one problem across the levels
Not for reading out. Take the structure and rewrite it for their real case (their brand, their app, their amounts).

| Level | Washing machine repair | Household money | Family chores and dates |
|---|---|---|---|
| 1 | "The washing machine shows error E18, what is it?" The first answer, and they call a repair service. | "How can I save money?" General advice. | "How do we split the housework?" General advice. |
| 2 | They describe what they did and what is happening; AI asks, they try things and report back what didn't help. | They go through with AI where they probably spend most; they challenge the estimates. | With AI they come up with a system that fits their week. |
| 3 | "From the manual for my model, list what the error means, the three most common causes, what I can check myself and when to call a repair service. Give the manual page for each." | "Turn this statement into a table of expenses by category. Mark what can't be classified, don't guess." They check five rows. | "From this message from school, list the dates and who has to bring what. Don't add anything that isn't there." |
| 4 | A household folder: manuals, warranties, date of purchase, who repaired what. Next time nothing is explained again. | A project with category rules and regular payments; every month they only add the new statement. | A "family" folder: who has what, after-school activities, regular dates, rules. |
| 5 | AI finds the receipt and the warranty in the mail and proposes a service date for the calendar. | AI finds invoices and subscriptions in the mail and compares them with the statement. | AI reads the messages from school in the mail and proposes events for the calendar; the user approves. |
| 6 | A table of household appliances that computes when a warranty ends and when maintenance is due. | Code makes a chart from a year of statements and finds subscriptions that are still being paid. | A simple page with the week's tasks that everyone at home can open. |
| 7 | Watches maintenance dates and gives a reminder. **A smart washing machine** only if the manufacturer makes the appliance's status available ([tools.md](tools.md)). | Every month it prepares an overview by itself and points out what is out of the ordinary. | Every Sunday it prepares an overview of the week and points out clashes. |
| 8 | Usually makes no sense: one appliance doesn't need a team of agents. | One agent looks for savings, a second verifies the terms of contracts, a critic tries to knock them down. | Usually makes no sense. |

**Buying a car** on all 12 levels: the "Car" rows in [levels.md](levels.md). It also suits a holiday, children's camps, after-school activities, a bigger
purchase for the home: in all of them you collect from several places, compare and choose.

**What they should take from it:** levels are not grades. For a washing machine repair 4 is enough, for buying a car 8 pays off. Being able to tell where to
stop is as important as being able to go higher ([projects.md](projects.md), Ceiling).

## Entry
Journal `Topic: what-ai-can-do-1` (session 3), `Topic: what-ai-can-do-2` (session 4): what surprised them, what they could do by themselves, which problem they
want to solve. Explain new terms right away (skill `explain`). The day's record is `output` (the demo produced a table or another file; save it to
`my/projects/demo/`), track `ai`. They can finish reading at home: offer to leave them one page from today's example in a file, "your problem on six levels".
