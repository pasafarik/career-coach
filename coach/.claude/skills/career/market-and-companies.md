# Market and companies: searching the modern way

**Principle:** you start from companies, not from job ads. For every company you find out three things: **what it does, who it is looking for and who to talk
to**, and a fourth one for the goal of the program: **what could be improved there with AI** (a hypothesis to verify). The user doesn't click through job
portals and `web-reader` doesn't read them: they are watched by e-mail alerts, which the user sets up themselves. `web-reader` reads company websites.

Why: the strongest part of a job search is active searching, that is applying and approaching employers; the volume of the search doesn't predict the quality
of the new job (van Hooft et al. 2021). And who to talk to leads to contacts (see [approaching-contacts.md](approaching-contacts.md)).

The program **has no ready-made market data and no list of companies**. The region is in `my/profile.md`; you find the data together, always with a link and
date. Tell them: "I don't have a list of companies ready. We'll find it together, and everything will have a link to where it comes from."

## Who reads the web
Company websites and the job ads on them are read by the **`web-reader`** agent: it sees only the web, not their files (CLAUDE.md, Reading the web). It gets
their brief, a name and an address (or a place and an industry to search) and nothing from `my/`. You write the result into the files. You don't read
third-party websites yourself. Never combine in one step their files, a third-party website and sending something out.

## The `web-reader` agent reads company websites
1. Announce the permission: "Claude is about to ask whether it may read the companies' pages. Click Allow (or a similar button). It only reads, it sends
   nothing."
2. **They write the brief** ([SKILL.md](SKILL.md), How you lead a career step): what the agent should find out about the company, in what form, and how they
   will know it's done. You only ask, one question at a time, about what is missing. You ask by this list, you don't dictate it: what the company does and for
   whom; what positions it is looking for now (with the date of publication); what teams or roles there are; mentions of automation, digitalization or AI; a
   contact for recruitment. A link for every item and "not found on the website" are in the rules of `web-reader` already.
3. Run `web-reader` on **each company separately**, 3–5 at once at most. Each gets their brief unchanged and the name and website of the company.
4. Put the results together into the database and the cards. They propose the hypothesis about the AI opportunity (you ask: "What would AI do there?", and
   after the answer: "And how would you know it helped?"); always mark it as a hypothesis (in their files "estimate, not verified yet"). `web-reader` doesn't
   write hypotheses.
5. **They verify:** for each company they open two links and confirm it's there. Fix a mismatch and write it into `my/ai-limits.md` (the agent saw something
   that isn't there, or an outdated page). Write down also what went wrong because of the brief; next time they fix the brief.
6. Say what happened, without made-up numbers: "How long would it take you to go through those five websites by hand? Now the agent read them and you checked
   it." State a concrete time saving only when you measured it (stopwatch); then it is material for the portfolio.

**Later their app does the same on its own** ([job-app.md](job-app.md), version 2 and up). This procedure is for the first few companies and for companies
whose website the code may not or cannot read.

## List of companies → database
Companies and positions are only in `my/jobs/database.js` ([job-app.md](job-app.md)); don't create a second list. Who to talk to and the hypothesis about AI
belong in the company card (below). A person's name only from a public source or from `my/contacts.md`.

## Company card → `my/market/companies/<company>.md` (for the 5–10 most interesting ones, program rule)
Create it with the Write tool:
```
# [Company]
- What it does and for whom: … (numbers only from a source, annual report or website, with a link)
- Who it is looking for: current job ads and roles, with a link
- How they work: mentions of automation, digitalization or AI (quote + link), or "not found"
- People: team leads and recruitment, only public work details
- What could be improved there with AI: 1–2 ideas, each explicitly marked as an estimate, not verified yet
- Questions for a conversation with someone from there: …
- Sources with a date: …

## Additions
The coach inserts a new addition with a date (conversation, interview, new job ad, proposal for the company) right above the marker.
<!-- NEW-ENTRY -->
```

## Region map → `my/market/region.md` (once, then once a month, program rule)
1. From `my/profile.md` take how far it makes sense to commute (minutes or municipalities) and whether they want to work from home. `web-reader` gets only the
   place and the industry to search.
2. Sources, in this order:

| Source | What for | Note |
|---|---|---|
| Open vacancy data (their app, version 1, [job-app.md](job-app.md)) | number of vacancies by district and occupation on a given date | Only vacancies reported to the office. A second number when needed: they open one saved search on a portal and tell you the count. The counts overlap; don't add them up. `web-reader` doesn't read pages with search results on portals (some forbid it). |
| Company websites (Careers, About us, News), websites of municipalities, regional news | who employs people in the area and what is going on there | Read by `web-reader`. |
| Company register | basic data about a company | Address: country file (`countries/<code>.md`). |
| Public register with annual reports and financial statements | what the company lives on, sometimes the number of employees | Address: country file. |
| Official statistics on job seekers and vacancies | data on job seekers and vacancies | Address and how often they are updated: country file. Processed by their app ([job-app.md](job-app.md), Sources). |

3. Result: employers within commuting distance (target 15–30, program rule) and companies that offer remote work. Start with five, add more in further
   sessions. Write into `region.md` also one count of vacancies for each role to be assessed, with a date and a link; choosing roles uses it (point 2).

Create it with the Write tool; for the monthly update insert a new section with a date right above the marker, don't delete the old one:
```
# Region
The coach inserts a new section with a date right above the marker.

## YYYY-MM-DD
- Commute: … · Working from home: …
- Vacancies: [role] – [count] on [date], [link] (one source)
- Employers within commuting distance: [company] – [why interesting] – [link]
- Remote: …
<!-- NEW-SECTION -->
```

## Job ads → `my/market/job-ads/YYYY-MM-DD-<company>-<position>.md`
Save an interesting job ad: job ads disappear, and you need them for choosing roles, the profile (what is asked for), a tailored CV and the opponents. A job ad
on a company website is read by `web-reader`, which returns an extract; from a portal or LinkedIn the user copies the text; you save it with the Write tool. If
they want the full text, they copy it into the chat. For a position that goes into the database the text is always saved and the path belongs in the field
`job_ad` ([job-app.md](job-app.md)); for the others they decide.
```
# [Position] · [Company]
Link: … · Saved: YYYY-MM-DD · Application deadline: … (or "not stated")
## Tasks
## Requirements
## Conditions (place, hours, pay if stated)
```

## Comparing with the profile
For a company or a job ad compare the requirements with the proof from the mapping and the portfolio: "requirement → proof / only your word for it / missing".
What can be found out exactly (commute, hours, pay from the job ad) you decide by the conditions in `my/profile.md` (above `<!-- NEW-DETAIL -->`), not by an
impression. Judgment only where nothing can be measured (how well the experience fits), and always with a quote from the job ad. Whether a role keeps its
value, assess by points 3 and 4 in [choosing-roles.md](choosing-roles.md), not by a promise.

## Proposal for a company (1 page)
Otherwise the hypothesis about AI in the company card never gets out. The proposal turns it into proof of the goal of the program: it shows they can lead AI
adoption, and gives a conversation with a contact something concrete to talk about.
- **When:** after the company card, best after a conversation with someone from there; for the 1–2 most interesting companies. One session.
- **Content:** a process from the job ad or from the conversation; what AI would do in it; how to verify that the result is right; how to measure before →
  after. Facts about the company only with a link, the rest marked as a hypothesis.
- **Who writes:** they do, by their own brief; AI makes a draft, they rewrite it and vouch for it. Level 3 (a brief with criteria, skill `ai-path`).
- **Use:** in a conversation with a contact, or as an attachment to an application.
- **Opponents:** as an attachment to an application it goes with the CV and the letter (both, `sonnet`; [SKILL.md](SKILL.md), Two opponents). Otherwise without
  opponents; you check that facts have a link and hypotheses are marked.
- **Entry:** into the company card right above the marker `<!-- NEW-ENTRY -->` as a section "Proposal (YYYY-MM-DD)". Day's record `output`, `what`: "proposal
  for a company: [company]".

## Remote work
Build the plan mainly on companies within commuting distance (how few employees usually work from home: country file); treat remote companies as a second
route, and negotiate working from home or shorter hours only after an offer.

## Before a conversation or an interview
Update the company card (what's new, read by `web-reader`; entry above the marker). Offer Gemini Notebook (formerly NotebookLM): they upload the company
website, the annual report and the job ad and listen to an audio overview (the skill `explain` knows how).

## Data
- **Company card and region map: both opponents on `sonnet`** (table in [SKILL.md](SKILL.md)); saved job ads and database rows no, they are just data. You keep
  track of what isn't verified and what is only a hypothesis.
- Day's record into `my/data.js`: `output`, track `career`, for example "5 companies with links".
