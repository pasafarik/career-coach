# Examples by area and level

**Inspiration, not a menu of projects.** Show one to three ("look, this is the kind of thing you can do") and then ask what the user needs to solve. General
examples, not based on their CV; adapt them to what they tell you. Each line: **task** → what they hand over to AI → how they verify it. The number in square
brackets is the level the example suits. Alternate areas (dimension breadth); the best example is always their own problem from the backlog
`my/projects/problems.md`.

## Job search
- [L1] **Rewrite a paragraph of a cover letter** → AI rewrites it → second round: what is generic, what is missing.
- [L2] **CV against a job ad** → AI plays a skeptical recruiter → every statement quotes the CV or the ad.
- [L2] **Practicing an interview question** → first they answer by themselves, then AI challenges it → they rewrite it in their own words.
- [L3] **A table from 10 job ads** (company, role, requirements, closing date) → a brief with criteria → they check 3 rows against the ad.
- [L3] **An e-mail to a former colleague asking for a 20-minute conversation** → AI drafts three versions → they choose one and edit it; nothing goes out
  without them reading it.
- [L4] **Project "Job search"** (CV, what they want and don't want, rules) → every letter starts there → a new conversation answers correctly without
  explaining.
- [L5] **A table of applications from the mail** → an agent reads the companies' replies → they check 5 rows against the mailbox.
- [L5] **Interview dates in the calendar** → an agent proposes them and marks clashes → the user approves.
- [L6] **Vacancies in the region from open data** → code filters and draws a chart → they verify one number by hand.
- [L6] **Their own website with the AI portfolio** → a design based on websites they like, AI builds the page → two people try it, one change based on them
  (skill `career`, `own-website.md`).
- [L7] **Morning overview of new job ads** → a routine watches the chosen sources → a log, failures reported.
- [L8] **Choosing job ads with a team of agents** → collectors, an evaluator, a critic ("why will this job be gone in a year?") → they write down what the
  critic rejected.
- [L9] **A wiki of employers in the region** with a source and date for every fact → an agent reads it both for job ads and for an interview.
- [L10] **40 past job ads marked "fits / doesn't fit"** → a test of the evaluator → how often it agrees with them, in numbers.

## Office and public administration
- [L1] **Politely decline a meeting** → AI drafts it → a second round on the tone.
- [L2] **Preparing for a difficult conversation** (a colleague, a customer, a member of the public) → AI plays the other side → they write down three answers
  that worked.
- [L3] **Tasks from meeting minutes** (who, what, by when) → "don't add anything that isn't in the minutes" → a check against the minutes.
- [L3] **A one-page summary of long guidelines** → a reference to the article for every sentence → they verify 3 references.
- [L3] **A reply to a frequent question according to the rules** → a brief with the rules and forbidden promises → a check against the rules (test C in
  [survey.md](survey.md)).
- [L4] **Project "Replies"** with rules, tone and five samples → a new reply without explaining.
- [L5] **The calendar for next week** → clashes and missing documents from the mail → a check of two meetings.
- [L6] **Checking forms or tables** (missing fields, wrong dates) → code marks them → it must catch a row that is wrong on purpose.
- [L7] **Weekly summary of open tasks** → a routine from a table → when the table is missing, it reports it.

## Tables and data
- [L2] **Explain this formula to me** → AI explains → they try it on one row by hand.
- [L3] **Clean up a contact list** (duplicates, phone number formats) → a brief with rules → they check 10 rows.
- [L5] **Household expenses from a bank statement** → categories → one category by hand.
- [L6] **Subscriptions that are still being paid** → code finds repeated payments → they verify two payments in the statement.
- [L6] **A chart of expenses by month** → code computes, the model only describes → the total of one month by hand.
- [L6] **Comparing tariffs (energy, phone) by their own consumption** → code computes the price per year → one tariff by hand from the price list.
- [L9] **Category rules that learn** (new shop → category) → the lessons carry over into the script.

## Mail and calendar
- [L3] **A draft reply to a long e-mail** → a brief: what it may promise and what not → a check of the promises.
- [L5] **Unanswered e-mails older than 3 days** → an agent reads → they check two to see if they really have no reply.
- [L5] **A weekly plan with fixed points (work, family, after-school activities)** → calendar + task list → a plan as a file; the user puts into the calendar what they approve.
- [L5] **Invitations and dates from school or after-school activities** → an agent extracts the dates into a file the user imports into the calendar → a check of one date.
- [L7] **A reminder with the next step** → a routine writes the next step from the journal into a file and shows a notification.

## Websites
- [L1] **Which used car for a family** → the first answer → (the car story in [levels.md](levels.md)).
- [L3] **What a company does and who it is looking for** → AI reads the company's website → a link for every statement, they verify two.
- [L5] **An extract from a careers page** → the page is read by an agent that can't see their files (`web-reader`) → a link and date with the extract.
- [L6] **Job ads from a careers page into a table** → code → a check "number of rows > 0", an address in every row.
- [L7] **Watching for new job ads or prices** → a routine → it reports only what is new, and failures.
- [L8] **Looking for a used car** → a planner, collectors (can't see their files), an evaluator, a critic → the critic attacks the top 3.

## Learning (NotebookLM and others)
- [L1] **What is a "digitalization coordinator"?** → AI explains → they verify on two job ads what the role really does.
- [L2] **An audio overview of a new role** from job ads and articles → listening → a quiz.
- [L2] **Preparing for an interview from a company's website and annual report** → questions with citations → they click the citations.
- [L3] **A manual or contract** → questions, answers with citations → they find one answer in the source by themselves.
- [L4] **Notebook "My fields"** with materials they use repeatedly.

## Household and personal life
- [L2] **Deciding on a bigger purchase** → AI as a thinking partner (what I need, the budget) → they challenge the first proposal.
- [L3] **A weekly meal plan from a supermarket flyer and what is at home** → a brief with constraints (allergies, time) → a check of the constraints.
- [L4] **Project "Family papers"** (contracts, insurance, dates) → questions with a link to the document.
- [L5] **Payment and contract renewal dates into the calendar** → a file they import, a check of every date.
- [L6] **An overview of energy consumption from meter readings** → a chart → one month by hand.

## Small company and online shop
- [L3] **Descriptions of 20 products** from a table → "nothing that isn't in the table" → they check 5.
- [L3] **The most common complaints from 10 customer e-mails** → AI ranks them → a quote for each.
- [L4] **Return rules and the tone of replies** as a project → replies without explaining.
- [L6] **Goods with fewer than 3 pieces in stock** from an export of orders → code → a row that is wrong on purpose.
- [L7] **A daily report on stock and unanswered reviews** → a routine → failures reported.
- [L9] **"The brain of the shop"** (products, suppliers, lessons from past campaigns) → two agents read it.

## Bringing AI into a team (the goal of the program)
This is where the thing companies want from the user comes from: improving a team's work and proving it with numbers. While they don't have a job, a pilot can
be done at a small company they know, in a club or at a school, with permission.
- [L2] **What takes the team the longest** → AI prepares questions for 15 minutes with a colleague → the colleague confirms the list.
- [L3] **A pilot on one task** (replies to frequent questions, meeting minutes) → a brief with a template → time and mistakes 2 weeks before and 2 weeks after.
- [L3] **Half an hour for colleagues: the second round and verifying** → they show it on the colleagues' task → how many of them used it within a week
  (dimension sharing).
- [L4] **A team project with rules and samples** → a new colleague gets the right answer without explaining.
- [L5] **A shared mailbox → a table of requests** → they check 10 rows → how much time a week it saved.
- [L6] **A weekly report from an export** instead of retyping by hand → a check of the totals → minutes before and after.
- [L7] **A Monday overview for the team** that runs by itself → failures reported → how many people read it.
- [L8] **A text for customers with a critic** → the critic checks it against the company's rules → how many mistakes it caught.
- [L9] **"How we do it here" with sources** → how many fewer repeated questions there are.

Every example in this section ends with a case in `my/portfolio/` with the impact before → after and how they measured it.
