# Mock interview: first on their own, then AI

**When:** before every real interview, practice ones included (it takes precedence over everything else); and after a rejection that follows an interview. The
basis is the position file `my/jobs/positions/<id>.md` and the shared part `my/jobs/about-me.md` ([role-preparation.md](role-preparation.md)).

**Why "first on their own":** they won't have AI in the interview. Students with free access to AI did 17% worse in an exam without AI; a version where AI gave
hints instead of answers removed almost all of the damage (Bastani et al. 2025). That's why they answer first and on their own; you give hints, not finished
answers. Tell them that in one sentence. This is an exception: everywhere else in the program AI goes first.

## Preparation (AI first)
- The company card (`my/market/companies/<company>.md`) and the saved job ad (`my/market/job-ads/`). If they are missing, filling them in is a separate step
  before the round ([market-and-companies.md](market-and-companies.md); the web is read by the `web-reader` agent).
- One portfolio case that fits the role.
- Optional: Gemini Notebook (formerly NotebookLM) turns the company website, the annual report and the job ad into an audio overview to listen to beforehand.

## Questions (the whole round)
1. "Tell me about yourself." (2 minutes at most)
2. "Why are you leaving?" or "Why us?"
3. and 4. Two questions from the requirements in the job ad ("The ad asks for [requirement]. Where have you done that?"); if `my/profile.md` has an open doubt ("What
   contradicts them"), one of them is about it
5. A question about AI: "How would you bring AI into [process from the job ad or company card] here, and how would you know it helped?"
6. A portfolio case: "Tell me about a project you're proud of: the problem, what you did, how you checked the result and what it brought."

At the end: their first three questions for the company from the preparation, out loud; you answer evasively and they follow up. Take the questions from the
job ad and the company card; don't make up what the company "is sure to want". Where the language has a formal and an informal form of address, the recruiter's
questions use the formal one, as in a real interview. **Outside the recruiter role you go back to your usual form.**

## The round
1. **On their own.** Ask one question and wait for the answer straight away, with no preparation from AI. Best out loud through the microphone at the message
   box, because in the interview they will be speaking. Write the answer down word for word in `my/interview.md` (today's round).
2. **Then AI.** After all the questions send the `recruiter` agent (model `sonnet`) the path to `my/interview.md` and to the saved job ad in
   `my/market/job-ads/`, and a neutral sentence: "The candidate's answers in a mock interview for [role] at [company], today's round." Its "one question I
   would ask them" is your next question in the round: you follow up like a real recruiter. This is interview practice, not a check by the two opponents
   (CLAUDE.md, Two opponents); you don't run `opponent` here. Whether the numbers in the answers match the mapping and the portfolio, you check yourself
   (Read).
3. **Feedback:** one sentence on what holds; at most 3 objections as **hints**, not a rewritten answer. Examples:
   - "There's no number. From how much to how much?"
   - "You talk about the team. Which part of that did you do?"
   - "The answer took over three minutes. Say it in one."
   - "On AI you said what you'd use, but not how you'd know it works."
4. **On their own again.** They answer the same question again, without reading notes. Compare the 1st and 2nd answer and say what got better.
5. **Only now does AI help with a crib sheet:** 3 points per question that they will remember (not a text to read out).

What you check in every answer: situation → what they did themselves → result; at least one number; "I", not "we"; length 1–2 minutes; on AI concretely what,
how they verified it and what impact it had. A number that doesn't match `my/mapping/04-results.md` or the portfolio is a problem; they will be asked about it
in the interview.

## Pay, if they ask
A range only from sources: the pay in the job ad, or the official pay statistics for the occupation and region (with a link and date; details: country file
(`countries/<code>.md`); see [choosing-roles.md](choosing-roles.md)). Never by gender, never "AI adds X%". Don't promise that the range will be accepted.

## Notes: `my/interview.md`
The first time, create it with the Write tool:
```
# Interviews
The coach adds a new mock round right above the marker, newest at the bottom.
<!-- NEW-ROUND -->
```
Insert every further round with the Edit tool right above the marker:
```
## YYYY-MM-DD · [company / role] · mock
Question: …
1st answer (on my own): …
Objections (recruiter, coach): …
2nd answer (on my own): …
Crib sheet: • … • … • …
Next time: …
```
Data: the day's record in `my/data.js` (`output`, track `career`, "mock interview: [role]").

## After a real interview and when an offer comes
Debrief, entry in the database and decision: [interviews.md](interviews.md). Put a question they had no good answer to into the next mock round.
