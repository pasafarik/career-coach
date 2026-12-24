# Interviews: practice first, then where they want to work (J8 to J10)

**Order:** about 5 practice interviews → positions they really want → decision. The first interview for a dream job is not the place to practice. **Before they
start:** LinkedIn up to date and at least 2 portfolio samples they can tell in 2–3 minutes (J6), and the shared part about them
([role-preparation.md](role-preparation.md)). An invitation that comes on its own has priority even without that.

## Practice interviews (J8)
**Why:** an interview is a skill. A mock interview with the coach teaches the answers, a real person teaches pace, silence, unexpected questions and nerves.
They also learn how things work in those roles. **The aim is five** (program rule, not a research result); stop earlier when the last two debriefs show that
the answers hold, or when no invitations come for 6 weeks from the first application (you may suggest it too).

**Which companies to label `practice`** (they choose, from the database):
- a role similar to those they want, but a company, place or conditions because of which they would rather not go there;
- **not** a company labeled `want`, nor its sister company or the same HR person (in a smaller region people know each other);
- at least one thing they really want to find out there or that could change their mind. Without that it is only the company's lost time and a slot someone
  else could have had.

**Fair to the company:** they tell the truth about themselves, come prepared, and once they know they don't want it, they say thank you and withdraw in time.
At least once let them try a second round too, when they are invited and not decided yet. When a position starts to interest them, they relabel it to `want`.

**How they get to them:** they label 10–15 positions `practice` (not every application leads to an interview; adjust the number by the replies) → send
applications ([search-plan.md](search-plan.md), Applications) → after an invitation the steps below.

**Steps for each company:** the part for the position and the questions ([role-preparation.md](role-preparation.md)) → one mock round
([mock-interview.md](mock-interview.md)) → interview → debrief the same day → **one thing** they will do differently next time. Start with the company that
matters least.

## Recording (and notes when it isn't possible)
**Record every interview whenever it is possible.** Details fade quickly after an interview; the transcript shows what was really said.
- **Online:** Voicenotes on the computer (Mac and Windows) records the call and makes a transcript without a bot in the call. For free it transcribes at most
  30 minutes of one meeting and 200 minutes a month; a longer interview needs a paid month (9 USD, voicenotes.com, checked 23 Dec 2026). History is free for
  only 14 days, save the transcript to the folder the same day. **Try their language and the sound of the other side the day before** on a call with someone
  they know.
- **In person or by phone:** a voice recorder on the phone. Transcript: upload the file to Voicenotes (3 a month for free), or whatever the phone can do.
- **Whether they must mention it depends on the law where they live.** Find it out before the first recording: country file (`countries/<code>.md`), without
  one the `web-reader` agent (link and date).
  - **Recording without the other side's consent is an offense there** (such as in Germany): they record only with consent; say so plainly and don't leave it
    open: "There you may record only when they agree. Ask at the start: 'Would it be all right if I recorded this, only for my own notes?' If they say no,
    we'll write it down right after."
  - **Otherwise** they decide by the situation; don't say they must announce it, and don't lead them to hide it. Tell them what we know, so they decide with
    the whole picture, and put what applies in their country in place of the brackets: "It's fine to say it; companies have interview recorders too. Just
    mention it in passing: 'I'm recording this so I don't have to write, only for my own notes.' Then there is no problem. If you don't mention it: [what
    applies in their country]. With someone from Germany record only with consent, there it is a criminal offense. How you do it is up to you."
- **When there is no recording** (the company said no, or it isn't suitable), nothing is lost: **right after the interview, the next day at the latest** they
  dictate everything they remember, in order: what they were asked, what they answered, what was said about the work, numbers, what was promised, how it felt.
  You then ask about what is missing.
- **Who will see the recording:** the sound is processed by the Voicenotes service and the transcript by Claude; tell them that. They send it to nobody else
  and publish it nowhere. After the debrief they delete the sound and the transcript in Voicenotes too.
- **Files:** the transcript as text into `my/jobs/positions/<id>-transcript.md` (Write). Shorten names of people from the company to their role ("team lead");
  after the debrief it is enough to keep the extract and delete the transcript.

## After the interview (the same day)
1. **They go first, without the transcript.** Three questions, one per message: "What went well?" · "Where did you get stuck?" · "What surprised you?"
2. **Transcript or notes.** Find in them: the questions that were asked; answers longer than 2 minutes or without an example; what they forgot to ask; what was
   said about the work, team, money, AI. Quote, don't fill in.
3. **Back into the database** (`my/jobs/database.js`): overwrite the estimate of the work with what was said; add scores for the criteria they now know the
   answer to, with the fact and "interview" with a date in `why`; `from_interview` with a date; status, next step and when the company will get back. **They
   confirm every row.** Say aloud what changed against the estimate: it will also make the estimates for similar positions more precise.
4. **Back into the preparation:** answers into the table of questions in the position file; a new question from the company into `my/jobs/about-me.md` (hard
   questions, above `<!-- NEW-ENTRY -->`); what they learned about the role into its card (`my/market/roles-up-close/`).
5. **One thing for next time** and one mock round only on that. Record it into the position file above `<!-- NEW-ENTRY -->`.
6. **Thank-you** by the next day: a draft from their brief, they send it.
7. **Data:** increase `career.interviews` in `my/data.js`; at the first one (the count was 0) a jump `career` "first interview: [company]". The day's record
   `output`. A practice interview counts the same.

After the third interview compare the extracts and debriefs (level 9 on a small scale): which questions repeat, where answers still take long, what companies
respond to best. Lessons into `my/jobs/about-me.md`.

## Interviews where they want to work (J9)
- The same steps, more preparation: an up-to-date company card, someone from the inside for 20 minutes ([approaching-contacts.md](approaching-contacts.md)), a
  one-page proposal for the company ([market-and-companies.md](market-and-companies.md)), two mock rounds on different days.
- Don't start all `want` positions at once: begin with the second best, not the first.
- Plan parallel interviews so that offers can come in the same week; then there is something to compare.
- **Rejection:** [search-plan.md](search-plan.md), Rejection and silence. In the database `rejected` and the reason, if known.

## Decision about an offer (J10)
1. **The offer in writing.** Jump `career` "offer: [company]", status `offer`. Conditions into the position file: pay, hours, place, start, probation period,
   by when to answer. **When it is the only one:** have them ask for more time when another interview is running, and compare it by the criteria with the best
   position in progress and with the option of searching on.
2. **Criteria from J5, don't add new ones:** otherwise people unconsciously choose by what they already like. When a new one is really needed, score all offers
   by it.
3. **Each criterion separately,** for all offers side by side, with the fact and how we know it. The overall impression only at the end; Daniel Kahneman
   recommends the same procedure for big decisions.
4. **Empty places:** what do we not know yet that would change the result? Calling and asking is fine; an estimate isn't enough.
5. **A conflict between impression and numbers is information.** "The table says A, you want B. What doesn't the table see?" Either a criterion is missing, or
   a weight is wrong.
6. **Both opponents** (`sonnet`) on the position file and the criteria, plus at least one counter-argument of yours. Recommend talking it over with a person
   they trust.
7. **Negotiation:** money, hours and work from home only after the offer. How common work from home and part-time are: country file.
8. **They decide.** The decision and three reasons into `my/plan.md` right above `<!-- NEW-DEVIATION -->`. They thank the other companies. If they accept,
   status `accepted`; if they decline, `withdrew` and back to J9.
