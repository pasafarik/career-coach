# Preparing for a role (J7): what to say about themselves and what to ask

For every position they go for, they have two things: **what they will say** and **what they want to find out**. The second is just as important: without the
company's answers there is no way to decide. An interview is a conversation between two sides, not an exam.

## A. The shared part about them → `my/jobs/about-me.md` (once, then only improved)
One to two sessions. They write it, first on their own (they won't have AI in the interview), then shorten it with you. Sections of the file: **Who I am**
(60–90 seconds out loud) · **Stories** (5–7: situation → what I did myself → result in numbers → what I would do differently today) · **Portfolio samples**
(2–3, 2–3 minutes each: problem → why with AI → how I built it and where I corrected AI → how I verified it → impact in numbers → what AI couldn't manage) ·
**Hard questions**.
- Take the stories from the mapping (part 04), the samples from the portfolio. Every story should cover something different: a conflict, a mistake, improving a
  process, learning, working with people.
- They say every part out loud and time it. Anything longer than 3 minutes they shorten themselves. **Write down right away** the part, the date and the length
  on the "Said aloud" line in `my/jobs/about-me.md`.
- Both opponents on `sonnet`; write their date on the same line. **Done when** they can say it without reading, the numbers match the mapping and the
  portfolio, and the opponents' date is filled in.

## B. The part for a specific position → `my/jobs/positions/<id>.md`
One session per position, faster for similar roles. Create it with the Write tool; if it already exists (from the application), only add to it:
```
# [Position] · [Company] (YYYY-MM-DD)
Label: want / practice · Job ad: my/market/job-ads/… · Company card: my/market/companies/… · Role: my/market/roles-up-close/…

## Why I'm good for them
| What they want (from the job ad) | My proof (story, case, result) | How I'll say it in one sentence |
|---|---|---|
What I'm missing and what I'll say to that: …
Why them (one sentence that wouldn't fit anywhere else): …
Which portfolio sample and why: …
What I would improve here with AI (estimate) and how I would measure it: …

## What I don't know and what I'll ask
| Question | Why I'm asking (which criterion) | Whom | Answer and date |
|---|---|---|---|

## Interview notes
<!-- NEW-ENTRY -->
```
- **What they are good at:** at most 3–4 lines, the most important ones for that role. They name what they are missing beforehand and prepare a sentence for
  it; don't hide it.
- Both opponents on `sonnet`, with the path to the file and to the job ad.

## C. The list of questions (the most important part)
**Where to take the questions from, in this order:**
1. **Empty places in the database:** every criterion without a score is a question. Start with those with the highest weight.
2. **Estimates:** what you two only estimated about the role ("what they probably do there"), verify it.
3. **Past experience:** what annoyed them in earlier jobs (mapping 05) and how to tell that it will be different here.
4. **The areas below,** if something is missing in the first three.

| Area | Example questions |
|---|---|
| Content of the work | "What did last week look like for the person in this job?" "Which part of the job ad takes the most time?" |
| Why the job is open | "Why is this job open?" "What happened to the person who was here?" |
| Success | "How will you know in three months that you chose well?" |
| Boss and team | "Who will I work with every day?" "How do you let people know when something isn't going well?" |
| Problems | "What slows the team down the most right now?" |
| AI | "What do you do with AI here today?" "If I find a way to speed something up, who decides whether we can try it?" "Which data must not go into it?" |
| Conditions | "What is the pay range?" "How does working from home work in reality, not on paper?" "How often do people stay late?" |
| Growth | "Where have the people who started here moved on to?" |
| At the end | "Is there anything about me that worries you and that I could explain right now?" "What is the next step, and when?" |

- Choose **6–8 questions**, put them in order of importance and write next to each **whom** to ask (HR, the future boss, a colleague). The first three must be
  asked even in a short interview.
- Drop a question whose answer is on the company's website; `web-reader` reads it beforehand.
- They ask about the past and about something specific ("how was it last week"), not about an opinion ("what's the atmosphere like here"). For a vague answer
  they have ready: "Can you give me an example?"
- Money and flexibility aren't rude questions. They belong with HR or in the second round.
- The same main questions for all companies: only then can the answers be compared side by side.

## Quick preparation (the invitation came before everything is ready)
One hour, in phase 1 too. Write everything into `my/jobs/positions/<id>.md`: save the job ad → every requirement in it with a proof, or what they'll say when they have
none (from the mapping; if there is only the first story, follow up with three questions, one at a time); say aloud which one has no proof → one sentence on
why them (from the company's website) → two sentences about themselves → one portfolio sample, if there is one → 5 questions
for the company → one mock round ([mock-interview.md](mock-interview.md)). In phase 1 leave out the database, also in the debrief after the interview
([interviews.md](interviews.md)); do record `career.interviews` and the jump. Then go back to the session you had started.

## Notes
Journal `Topic: role-preparation`. Day's record `output`, track `career`. In the database status `preparing`, only as long as the application hasn't gone out;
after an invitation `interview`. The status never goes back.
