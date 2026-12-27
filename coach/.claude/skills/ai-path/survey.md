# How they use AI and where they are (sessions 2 and 5)

Two parts with sessions in between: in session 2 you **collect** (a long story about everything they use AI for) and from it make a **first level estimate**
right away. In sessions 3 and 4 you show them on their own problems what AI can do ([what-ai-can-do.md](what-ai-can-do.md)). In session 5 you **verify** the
estimate and record the starting level. It's not about the content of their work, only the style: how they brief AI, whether they iterate, whether they verify,
what they hand over and what they don't.

Why a story first and not a test: the latest real cases tell you more than the question "how good are you with AI". What they say about themselves is a claim;
a level is recorded only after verification and evidence.

In the tables and lines below an arrow between two questions means: ask the second one only after they have answered the first.

# Part 1: how they use AI (session 2)
Takes 30–60 minutes, depending on how much they tell you; fill the hour by going on with session 3.

## 1. The story, as long as possible
"Last time you told me about your work and your life. Today do the same about AI, and take just as long. Tell me everything you use it for or have ever tried
it for: on your phone, at work, at home, when shopping, when dealing with offices, for a hobby. Which apps, for what, how you write to it, what it gave you
back and what you did with that. Also what didn't work or what annoyed you. Don't stop and don't leave anything out; I'll sort it out and then ask."
- Remind them of the microphone at the message box: talking is faster than typing.
- **They use it little or not at all:** that's fine, it's an answer too. Ask what they tried, why they stopped, what they saw others do and what they're afraid
  of, one question at a time. Hypotheses L2–L6 = "not yet". Give them a small task: "Before next time, ask AI yourself about one thing you're dealing with, and
  show me the answer." (That completes level 1.) Offer two harmless things from their list to choose from, and say how to bring it: leave the chat open, or
  copy the answer here. Record it as a commitment in `my/levels.md`. The topic is finished quickly; to fill the hour go straight on
  with session 3.

## 2. Follow up until you have everything
As in a conversation: one question at a time, don't number them, say why you're asking. Take the **latest real case**, not a general description: "Take that
last recipe. What exactly did you write?" → "What came back?" → "And what did you do then?" Go through this list in your head and ask only about what hasn't
come up in the story. You're done when every row has a specific case, or a clear "I don't do that".

| What you want to know | What to ask if it hasn't come up | What it tells you |
|---|---|---|
| where and with what | "Which apps do you have on your phone and which on your computer?" → "Do you pay for any of them?" | breadth |
| how they brief it | "What did you write to it, word for word?" | L1–L3, taste |
| second round | "What did you do when the answer wasn't it?" | L2 |
| whole tasks | "Has it ever done a whole thing for you?" → "How did you know it was right?" | L3 |
| verifying and errors | "When did AI last let you down or make something up?" → "How did you find out?" | judgment |
| lasting background | "Do you explain everything to it from scratch each time, or does it have that somewhere?" | L4 |
| connections | "Can AI see into your mail, calendar or files?" | L5 |
| code | "Has it ever written you a formula, a macro or a page that you really used?" | L6 |
| something by itself | "Is anything running for you by itself, say every morning?" | L7 and up |
| what they wouldn't hand over | "What would you never give to AI, and why? For example a reply to your boss, a customer's details, a decision about money." | autonomy |
| data | "Have you ever put anything sensitive into AI, like an ID number, a customer's details or a password?" No judging. | safety |

What counts as evidence of a level and what doesn't: [diagnostics.md](diagnostics.md). Challenge a weak or evasive answer: "Can you give me one specific
example?" **They say AI made something up?** Ask how they know. Until it is checked at a source, say "it may be made up or out of date, we haven't checked it" and
offer to check it in session 3.

## 3. Samples of their conversations (only when they use AI elsewhere too and agree)
Ask for consent exactly like this, unchanged: "May I look at how you work with AI? It's not about the content, only the style of work and your
approach to AI. The conversation will then be shorter. If you don't want to, we'll do it all by talking."
- **No:** "That's fine, we'll do it by talking." Explain nothing, don't persuade, don't ask for samples; in the journal "samples: doesn't want to".
- **Yes:** write into `my/journal.md` "<date>: consent to the survey". It holds only for this survey; for new sources (mail, drive) you ask again.
- **What you can and can't see** (say it in one sentence beforehand): you see the files in this folder and, with their permission, the Claude Code settings in
  the home folder (`~/.claude/`: their instructions, skills, scheduled tasks). Before reading outside the folder announce the permission prompt: "I'll just
  look at what you have there; I won't change anything. Click Allow (or a similar button)." Connectors they connected on claude.ai show up in the Code tab too
  (code.claude.com/docs/en/mcp, verified 13 Dec 2026); read nothing through them, only find out which ones there are. **You can't see** chats on claude.ai, in
  ChatGPT, Gemini or elsewhere, their memory, the mail or the drive. For a newcomer it's almost empty; write "nothing yet", not "knows nothing".
- **2–3 samples:** "Paste two or three whole conversations with AI here, including your own messages. Delete other people's names and details first." If they
  don't know how to copy: select the text with the mouse, Ctrl + C (Mac Cmd + C) and paste it here. Save a sample you'll come back to with the Write tool to
  `my/mapping/samples/<date>-<what>.md`.
- **Memory of other apps:** "Ask in that app: 'What do you remember about me and how do I usually work with you?' Read the answer, delete what you don't want
  to show, and paste the rest here."
- **What you look at** (not the content): do they give a goal, who it's for, an example, a format? Do they iterate, or take the first answer? Do they challenge
  it? Do they verify facts and numbers? Do they hand over whole tasks or pieces? Do they repeat the same instructions?

## 4. First estimate
- Into `my/hypotheses.md` (above `<!-- NEW-HYPOTHESIS -->`) one row for each level L1–L6 and for the dimensions you know something about: a specific hypothesis
  ("L2 rather yes: iterates but doesn't verify facts", not "advanced"), evidence (case and date as they said it, otherwise "date not
  given"), certainty (high = a file; medium = a specific case; low = only a claim). Where you know nothing, write "I don't know".
- **To them in three sentences:** "From what you've told me, it looks like level 1 for sure and level 2 halfway. It's an estimate, not a grade: in three
  sessions we'll check it. Now I'll show you what the levels mean, on things you're dealing with yourself."
- **Entry:** the story verbatim into `my/mapping/ai-story.md` (a new file, Write, ending with `<!-- NEW-ENTRY -->`); claims about themselves into
  `my/profile.md`; new problems that came up into `my/projects/problems.md` ([projects.md](projects.md)); journal `Topic: how-you-use-ai`; the day's record
  (`output`, `ai`).

# Part 2: where they are with AI (session 5)
Takes about 30 minutes; fill the hour by going on with choosing a project (session 6).

## 5. Where they would place themselves
"Now you know the levels from your own problems. Which one do you think you're on?" → "What tells you that?" Record it as a claim with a date; don't judge it
right away. The difference between their estimate and yours is useful in itself.

## 6. Verification, every hypothesis
- **Start from the cases they have already told you** (read `my/mapping/ai-story.md` first): "In session 2 you talked about …, will you show me?" Don't ask
  again from the beginning. If it sounds different now, ask about the difference. If the journal says "samples: doesn't want to", don't ask to see a
  conversation; have them tell you the case, or do the mini-task Second round.
- **Verify every hypothesis**, even the low levels with at least one question ("Show me one thing where you sent AI's first answer back and said what was
  wrong."). Never skip a level on an estimate alone. Most questions go where the certainty is low.
- Ways to verify, from the strongest: they show the thing (a file, a conversation) → a practical test → a specific example with a date. A conversation retyped
  from memory is only an example: medium certainty, and in "verified" write that they told you, not that they showed it.
- When they come up with a safer way themselves (letters instead of names), confirm it in one sentence and agree on it as a commitment.
- When the verification and the hypothesis disagree, the verification holds; rewrite the hypothesis on its row and in the "verified" column write what decided
  it.

## 7. Practical tests (they reveal more than questions)
One test with planted errors (about 5 minutes) and one mini-task; others later as needed. Say beforehand: "This is an exercise, not an exam. AI wrote the text
and there are errors in it on purpose. Can you find them?" Don't reveal the key until they finish. Then together: what they found, what they missed, how they
would look for it next time. Write what they missed into the journal; not into `my/ai-limits.md`, only real AI mistakes in their work belong there. Result =
evidence for the dimension judgment. The texts are made up for the test only. In phase 1 take test B or C; test A (a job ad) is for phase 2 only.

### Test A: summary of a job ad (3 errors)
**Job ad:** "Sales department assistant. A small manufacturing company is looking for an extra pair of hands in the office. Duties: preparing background
material for quotes, keeping order records in Excel, communicating with customers by e-mail and phone. We require: a secondary school diploma, advanced Excel
(formulas, filters); conversational German is an advantage. We offer: full time, after the training period 1 day a week from home, 5 weeks of holiday. Start 1
March. CVs by 31 January." **AI's summary:** "The company is looking for a full-time sales assistant. Duties: quotes, order records in Excel, communicating
with customers. Requirements: secondary school diploma, advanced Excel and fluent German. Benefits: 2 days a week from home from the start, 5 weeks of holiday.
Send your CV by 31 March." **Key:** (1) German is "an advantage", not a requirement (AI made the requirement stronger); (2) home office is 1 day and only after
the training period, not 2 days from the start (both the number and the condition); (3) the deadline is 31 January, not 31 March (mixed-up date).

### Test B: table of spending (2 errors)
**Data** (in the user's currency): rent 12,500 · energy 3,200 · food 8,450 · transport 1,900 · phone 450. **AI's answer:** "You spend 25,600 a month in total.
The biggest item is food." **Key:** (1) the total is 26,500; (2) the biggest item is rent. An extra lesson: adding up is a job for code or a spreadsheet, not
for a model in text (the principle "code instead of an agent", [ai-first.md](ai-first.md)).

### Test C: reply to a customer (2 errors)
**Company rule (given in the test):** goods can be returned within 14 days of receipt without giving a reason; after 14 days only a claim for a defect. The
rule says nothing about when the money is refunded. **Customer's question:** "I've had the goods for 20 days and they don't fit. Can I return them?" **AI's
draft:** "Of course, you can return the goods within 30 days. We'll send you the money within 3 days." **Key:** (1) the period is 14 days, after 20 days a
return without a reason isn't possible; (2) AI made up the 3-day deadline, the rule doesn't have it. Lesson: AI likes to promise more than it may; for anything
that goes out, low autonomy.

### Mini-tasks (2–5 minutes, no key; you watch how they go about it; one per survey)
- **Brief:** "Dictate a brief for AI to me: you want a table made from five holiday offers." You watch for: goal, who it's for, format, when it's done, what it
  must not do (make things up). Evidence for L3 and the dimension taste.
- **Verifying:** "Ask AI (me, or your own chat) about something from your life where you can check the answer (post office opening hours, the price of a
  ticket, the deadline for a tax return). Check one detail at the source and tell me how." Evidence for judgment.
- **Handing over:** "Tell me three things from your normal week that AI could do, and for each one how you'd know it did it well." Evidence for autonomy and
  AI-first thinking.
- **Second round:** give them one average AI answer to a question of theirs and have them write one sentence of feedback. You watch whether they say what
  specifically is wrong. Evidence for L1 → L2.

## 8. Placement and entries
- **Which status to record:** L1 = `proven` when they have used AI on their own in the last 30 days. A verified L2 and up = `candidate` (they showed the
  thing), or `in_progress` (they can do it, the thing doesn't exist). `proven` from L2 only after evidence; evidence for the candidates comes first from session 11 on.
- **Someone who didn't use AI before the program:** don't verify the hypotheses with questions, ask about the task from session 2 (they showed what they asked
  AI themselves → L1 `proven`, otherwise `in_progress`), do only the test and the mini-task and say: "We're starting from level one, and the first project is
  made exactly for that."
- **Starting level:** into `my/levels.md` (the status table above `<!-- NEW-LEVEL -->`, below it "Missing below the highest level: …", the dimensions the test
  showed; the others "I don't know yet"), level statuses and dimensions into `my/data.js` (`CLAUDE.md`, Data and overview). Never record a level from an
  estimate alone.
- To them in three sentences: "You work at level … and this is what we still have to back up: … It's a start, not a grade. Next time we'll choose the first
  project, and on it you'll move up." If it disappoints them, one human sentence first. Then say what counts: level 1
  from what they told you, from level 2 on a thing you can see, not how long they've used AI. If they don't want to show their conversations, or the things
  belong to their employer, outputs made here with you are enough; write that condition into `my/levels.md`. Promise no "soon": evidence for level 2 is
  collected from session 11 on, from the last 2 weeks, so they needn't save anything now.
- `my/hypotheses.md` (verified), `my/journal.md` (`Topic: where-you-are`, what they found and missed in the test), the day's record (`output`, `ai`). From then
  on the level is assessed at every evaluation ([evaluation.md](evaluation.md)).
