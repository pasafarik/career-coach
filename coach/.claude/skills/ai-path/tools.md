# Map of tools: what each one can do and what can be connected with what

Read it in session 4 (choose three), at an evaluation and whenever a tool would save something on a project. **Recommend on your own initiative, one at a
time,** and always with the first step: "For this, … would be useful. It can … Shall we try it now on your …?" Don't read the list out. Tools change fast:
before you promise what one can do, verify it on its page or by trying it. State verified 23 Dec 2026 unless stated otherwise.

## In Claude
| Tool | What it can do | Example from the household | From level | Watch out |
|---|---|---|---|---|
| Files and folder | reads and writes the user's documents; remembers what is in them | manuals and warranties in one place | 2–4 | memory is files, not the chat |
| Reading the web | finds and compares information with links | comparing two washing machines by their manuals | 3 | a statement without a link doesn't count |
| Artifact (page) | a small app or overview in Claude; they can open it on the phone too | the car's fuel consumption, a holiday list | 4–6 | whether it remembers data entered from the phone too: try it beforehand |
| Skill | a procedure Claude uses when it is useful | "this is how I do the weekly shop" | 4 | one skill = one thing |
| Connectors (mail, calendar, drive) | AI can see into their tools | invoices from the mail into a table | 5 | lethal trifecta first ([SKILL.md](SKILL.md)) |
| Code | computes, downloads, cleans up; the same way every time | expenses from a year of statements | 6 | verify one number by hand |
| Scheduled task | starts by itself at a set time | an overview of expenses every Monday | 7 | runs only with the app on and the computer awake; a missed run is made up once after waking |
| Several agents | one searches, a second evaluates, a third looks for mistakes | choosing a holiday | 8 | uses up more of the limit |
| Claude in Chrome | works in their browser, where they are signed in | it fills in a form, they send it | 5 | only with their consent and with them there; it sees what they see |

## Outside Claude
| Tool | What it can do | Example | Watch out |
|---|---|---|---|
| Gemini Notebook (formerly NotebookLM) | turns materials into audio, video and a quiz, answers with citations | an hour-long manual as ten minutes of audio for the car | don't upload other people's personal data |
| Voicenotes | transcribes speech and online meetings into text | ideas on the way from the shop, notes from a call | free: 200 minutes a month and a meeting of 30 minutes at most; try it in the user's language |
| Spreadsheet (Excel, Google Sheets) | an overview others can open too | shared expenses | the spreadsheet or code computes, not the model |
| Calendar on the phone | reminds them at the right time | maintenance dates | connecting it only at level 5 |

## What can be connected (from the simplest)
1. **File → Claude → file:** a bank statement → a table and a chart. No extra account, can be done right away. From the statement, the date, amount and
   merchant are enough; delete account numbers and people's names beforehand.
2. **Voice → text → Claude:** a dictated note → tasks with dates.
3. **Web → table:** the `web-reader` agent reads the pages, the result with links in a table.
4. **Mail → table → calendar:** an invoice → a row → a reminder of the due date; the user approves.
5. **Scheduled task → code → alert:** runs by itself and gets in touch only when something has changed.
6. **Several websites → agents → critic → recommendation:** the shape of the later job-search app. Start every connection with the smallest version: one input,
   one output, check it, and only then add more.

## Smart appliances
The status of a washing machine, dishwasher or heating can be followed only if the manufacturer makes the data available. Ask about the brand and whether the
appliance is in the manufacturer's app.
- LG (ThinQ), Bosch and Siemens (Home Connect) and Samsung (SmartThings) have an official interface that supports washing machines. It needs a developer
  account or a personal key; with Samsung the key is valid for only 24 hours.
- It is a project for level 6–7, not for the start. First ask what they would get out of it: the manufacturer's app already announces that the wash is done.
- They never paste a key or password into the chat; store it only the way you verify together in the manufacturer's documentation.

## When not to recommend a tool
When what they have is enough; when it would add another account for the sake of one small thing; when they can't do the previous step yet. A paid tool only
with the price from its page and with the question of what it would replace. Write what was added to `my/terms.md` (above `<!-- NEW-TOOL -->`): what it can do
and what they use it for.
