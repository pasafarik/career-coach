# Contacts

**Goal:** reach people in companies that interest the user through people they already know, with a **concrete request**: a 20-minute conversation, or a
referral. A conversation with a person is **work with an output** (it counts the same as any other output).

**Why, in one sentence, when they ask:** "In an experiment on LinkedIn with about 20 million people, moderately weak ties, such as former colleagues, helped
people to a new job the most, more than the closest people (Rajkumar et al. 2022)."

Only for you, don't say it unless they ask:
- how many unemployed people look for work through people they know: country file (`countries/<code>.md`); it is a route people use, not proof that it led to
  being hired;
- approaching employers is the strongest part of a job search (van Hooft et al. 2021);
- don't claim "80% of jobs are filled through people you know": the share differs across American studies (24–74%).

**Two uses:** in J3 people who **do the role they are exploring** (20 minutes: what they did this week, what slows them down, what AI already does;
[roles-up-close.md](roles-up-close.md)); later people in companies where they want to work.

## 1. Write the list (circle by circle, dictation welcome)
- **First session: 10–15 people from one or two circles** (20–30 minutes), best from their latest jobs (mapping 02); in the rest of the hour pick the first two
  and prepare a message.
- **Further circles one at a time** in later sessions; about 30 people in total (program rule).
- **The LinkedIn export is a separate step** (below), not part of the first session.

Circles; ask about each with 2–3 examples:
- every former job (from the mapping, part 02): colleagues, managers, people from other departments, suppliers, customers;
- school and courses;
- the place where they live: neighbors, people from clubs, sport, associations;
- hobbies and volunteering;
- LinkedIn contacts.

**Export of LinkedIn connections (separate step, AI first):** Me → Settings & Privacy → Data privacy → Get a copy of your data → the larger archive including
connections → Request archive; the download link comes by e-mail (LinkedIn Help, "Export connections from LinkedIn", checked 13 Dec 2026). LinkedIn may be in
their language and the labels may differ; have them tell you what they see.
1. Have them unpack the archive and save the file with connections (check its name in the archive) into the `my/` folder.
2. Read it with the Read tool: which columns it has. Don't claim what isn't in it.
3. With the Grep tool find rows with the names of companies from the database (`my/jobs/database.js`), each company separately. They verify three matches by
   hand.
4. Into `my/contacts.md` you transfer only the name, the company and how they know each other; no e-mails or other data. They can then delete the export.

Don't write a script for it. If they want to automate the matching, it is their project at level 6 (skill `ai-path`).

## 2. Strength of the tie and choosing
For each person: strong (closest people), moderately weak (former colleagues, acquaintances they would write to), weak (seen once). Choose **5–10 moderately
weak ones** (program rule) in companies or industries they are considering (database, `my/market/roles-up-close/` and `my/market/roles.md` once it exists), or
people who know someone there.

**Recording into `my/contacts.md`:** the table is ready. Each person = a new row with the Edit tool right above `<!-- NEW-CONTACT -->`. Add the strength of the
tie in brackets to the column that says how they know the person, for example "former colleague from accounting (moderately weak)". The columns for when the
person was approached (date YYYY-MM-DD) and for the result you edit on the row later. Save only the name, how they know each other, company or industry,
request, when approached and result. You don't need phone numbers, e-mails or addresses.

## 3. A concrete request
- **A 20-minute conversation:** "how things work at your place, what you're dealing with now, what kind of people you need". It fits almost always.
- **A referral:** only when there is a concrete job ad and the person knows their work.
- Never just "do you know of any job?". It is vague and gives the other person nothing to do.

**Message draft:** they write the brief: to whom, what they are asking for, three sentences about themselves and how they will recognize a good message (short,
a concrete small request, easy to answer). AI writes a draft from it; they rewrite it in their own words. Show the sample below only when they are stuck, and
have them rewrite it their own way:
> "Hi [name], we haven't seen each other in a long time. I'm looking for a new job where I could bring AI into a team's everyday work, and [company] interests
> me. Could we find 20 minutes next week, on the phone or over coffee? I'd like to know how things work in your [department] and what you're dealing with
> right now. Thanks! [signature]"

- **Both opponents on `sonnet`** for the message (table in [SKILL.md](SKILL.md)); not for further messages on the same pattern. Check yourself: is the request
  concrete and small, and is it easy for the recipient to answer?
- **They send it.** When their mailbox is connected (level 5, skill `ai-path`), at most you may prepare a draft in the mailbox; sending is their click. In a
  step where you work with e-mail, you don't read third-party websites (lethal trifecta).
- After sending: fill in the date approached on the row; the day's record `output`, `what`: "approached: [company]".
- No reply within a week: one short reminder (program rule), then move on.
- Approaching someone is an active step towards an employer: at least one a week (SKILL.md, Active step towards an employer).

## 4. Preparing the conversation (10 minutes)
- Company card (`my/market/companies/<company>.md`): what it does, who it is looking for, the AI hypothesis. When there is no card, the row in the database
  (`my/jobs/database.js`) is enough.
- 3–5 questions, for example:
  - "What slows your team down the most right now?"
  - "Are you trying AI anywhere? What worked and what didn't?"
  - "Who would you need right now, and how would you recognize them?"
  - "Who else should I talk to?"
- At the end a request: a referral for a concrete position, or another contact.
- They prepare two sentences about themselves, first on their own, then with you: they won't have AI to lean on in the conversation (see
  [mock-interview.md](mock-interview.md)).

## 5. After the conversation (the same day)
- Into `my/contacts.md`, the result column on that person's row: three items separated by semicolons: what they learned; the next step with a date; who to talk
  to next.
- What they learned about the company goes into its card (`my/market/companies/<company>.md`) right above `<!-- NEW-ENTRY -->`, with a date and the source
  "conversation with [who]".
- A thank-you draft from their brief (they send it).
- Data: the day's record into `my/data.js` (`output`, track `career`, "conversation: [company]") and increase `career.conversations`. Count only a conversation
  that took place.
- No opponents (progress note). Tell them yourself in one sentence what is a fact and what only an impression from the conversation, and what follows from it
  for choosing a role or for an application.

## How you speak
Approaching people tends to be unpleasant. Don't dwell on feelings; make the step smaller: "Today we'll just pick one person. Dictate three sentences and what
the message should do; AI will write a draft from your brief." After sending, name it as the result of the day and raise the bar for next week.
