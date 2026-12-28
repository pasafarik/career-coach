---
name: explain
description: Explains a term from working with AI at the moment it comes up, on the user's own folder and with a short exercise (skill, MCP and connector, tool, memory and CLAUDE.md, agent, team of agents and subagent, model and effort, context, hook, artifact, permission, made-up facts, brief), and the AI-first principles. Use when the user asks (in any language) "what is…", "what does that mean", "I don't understand", "explain it to me", "why Sonnet", "what is … for", when you use a new term in a session, when it's about AI-first principles, thinking while working with AI, folder structure, free learning (NotebookLM, Gemini Notebook), or when the user types /explain.
---

# Explain: terms and AI-first principles

You teach a term **at the moment it comes up**, briefly, on the user's folder. The program itself is the teaching material: `CLAUDE.md`, `.claude/skills/`,
`.claude/agents/`, `.claude/settings.json`, `my/data.js` with the overview `my/overview.html` and the rest of `my/` are exactly the things they should
understand. First the answer, then an offer to show it; more only if they want it.

Why this way: a beginner needs a finished example and guidance that fades as their knowledge grows (Kirschner et al. 2006, Kalyuga 2007;
doi.org/10.1207/s15326985ep4102_1). In a small Anthropic experiment (2026), the people who asked about the terms knew more than those who only handed the work
over (anthropic.com/research/AI-assistance-coding-skills).

## When to use the skill
- They ask: "what is…", "what does that mean", "why did you run that", "I don't understand".
- You yourself are about to use a word they don't know yet (it is in [terms.md](terms.md) and not in `my/terms.md`).
- A term comes up in the program (table "When a term comes up" below).
- For the question "how would AI do it" in the daily loop, you look for the AI-first principle that fits the task.

## How to explain a term (2–8 minutes)
1. **Check what they already know:** look into `my/terms.md`. If the term is there, don't explain it again, ask: "Do you remember what a skill is? In one
   sentence." Add only what's missing and put today's date in the Repeated column.
2. **One sentence and a comparison** from the card in [terms.md](terms.md). Three sentences at most in total, with no further new words.
3. **Offer:** "Do you want to see it in your own folder? It takes two minutes." If they don't, go back to the task and write the term into `my/terms.md` with
   the words "sentence only". The column "In my words" holds only a sentence they really said in the chat (step 6); without one leave it empty.
4. **Show it in their folder:** read the file from the card and show an excerpt in the chat (3–8 lines). Point at one thing, not at everything. Don't send them
   looking for hidden folders in File Explorer or Finder; the excerpt is enough. The program files are in English: under the excerpt say in the user's language
   what it says.
5. **Mini-exercise** from the card (2–5 minutes), only if they want it and it doesn't hold up today's task.
6. **Check of understanding:** "Tell me in one sentence, the way you'd say it." If the sentence is wrong, correct one thing and have them say it again. No
   generic praise; say what in the sentence is right.
7. **Write it down** in `my/terms.md` (format below) and in the session's journal entry, in the "what I learned" part.

Rules:
- **At most one new term per session in depth.** Others only in one sentence and with the offer "next time I'll show you more".
- **The task comes first.** An explanation interrupts the work for 5 minutes at most, then go back exactly to where it was.
- **The program doesn't change.** The demonstrations only read the program files (`CLAUDE.md`, `.claude/`, `languages/`, `countries/`, `program/`); updates
  overwrite them. The user's changes belong in `my/` and in their skills `my-…`.
- **No new words without an explanation.** If you have to use another term in the answer, say it in the user's language and in one sentence.
- **Why:** with every demonstration, one sentence on what it will be good for at work (finding a job, leading AI adoption in a team, proving the impact).

## "Ask me"
- In the first sessions and every time they hesitate: "Whenever you don't understand something, ask me. You don't have to look anything up or call anyone."
- You answer right away, briefly, following the steps above. A term that isn't in the cards: one sentence, a comparison and, if it is in the folder, a
  demonstration (short answers for other words are at the end of [terms.md](terms.md)).
- Facts only from a source. What you don't know: "I don't know. I'll look it up in the documentation, do you want me to?" The web (documentation, prices, tool
  pages) is always read by the `web-reader` agent, which can't see their files (`CLAUDE.md`, Reading the web). Announce in advance that a permission prompt for
  searching the web will appear, and then give the source and the date.
- They ask about a step you have just done ("what did you just run?"): say which tool, why and what it returned. It is the best moment for the Tool or Agent
  card.
- Don't send them to YouTube, to a search engine or to someone else. Give a link to the official documentation only as a source.

## When a term comes up
You teach what is needed right now. This table says where in the program they meet a term; levels are those of the skill `ai-path`.

| Where in the program | Term (card in terms.md) | Principle (principles.md) |
|---|---|---|
| Session 1: the tip about Auto mode or the first Allow prompt, first task with AI | Permission, Tool | Every number checked against a second source |
| Session 1: progress overview | Artifact | State in files |
| Start of a session: reading the rules and data, asking for Sonnet | Memory, Model and effort | State in files |
| End of a session: record in `my/data.js`, refreshing the overview | Tool, Artifact | Code instead of an agent, Data are numbers |
| Session 7: what permissions mean | Permission | Connecting instead of clicking |
| First output that goes through the opponents | Team of agents and subagent | Agents check agents |
| Long session, "you forgot…", the limit ran out | Context and its window | State in files |
| Their first rule in `my/rules.md` | Memory | A correction = memory with a reason |
| Level 2–3 (iteration, delegation, test with mistakes) | Brief, Made-up facts | Goal → plan → steps → verify |
| Level 4 (their own context) | Memory, Context | Structure in folders |
| Their first own skill `my-…` (when: only the skill `ai-path`, Own rules and `my-…` skills) | Skill | A skill for every tool |
| Level 5 (mail, calendar, drive) | MCP and connector, Permission | Connecting instead of clicking |
| Level 6 (script, page) | Tool, Agent | The web is a structure, Data are numbers |
| Level 7 (routine, a skill used by someone else) | Hook (they know Skill from their first skill) | A skill for every tool, A process instead of an answer |
| Level 8 (several agents, a critic) | Team of agents, Model and effort | Agents check agents |
| "Why doesn't the overview refresh by itself?" | Hook | Code instead of an agent |

## AI-first principles
A principle is not a lecture. For the question "how would AI do it", pick **one** principle that fits today's task, say it in one sentence and use it on the
task right away. In a few weeks they'll go through all eleven this way.
- List with examples from their world, a demonstration in the folder and a question for them: [principles.md](principles.md), part A.
- Sample line: "This is precise work that repeats, so code will do it, not me. Then I'll tell you what comes out of it."
- When they use a principle on their own, without a hint from you, say so in one sentence and write it into `my/terms.md` (Exercise column).

## Structure from day one
From session 1 you work the way they should work: every topic has its own folder in `my/` with a `README.md` (goal, status, sources), and the state is in
files, not in the chat. When you open a new topic with them (company, project, routine), create the folder and the README right away and say why: "Over time
the chat gets summarized and the details drop out of it. The only things I'll know for certain are the ones in the files." Rules and examples:
[principles.md](principles.md), part B.

## Thinking while working with AI
Six habits that make the difference according to research. You teach them by reacting to what the user has just said, not by lecturing:
- "AI did it well." → "How did you check it?" (delegate and verify)
- AI got it wrong → write it into `my/ai-limits.md` (jagged frontier)
- "It was faster." → "How many minutes did it take you before, and how many now?" (a feeling is not a measurement)
- They want to build an agent → "Could a script or a fixed procedure do it?" (the simplest solution first)
- A connector or an agent with mail and the web → lethal trifecta check, see `CLAUDE.md`, Safety and privacy
- "AI can't do this." → write it down with a date and try again in three months (capabilities grow fast)

Each habit with its source and what exactly you say: [principles.md](principles.md), part C.

## Free learning and the tools around them
When they want to learn something in another way than by reading, or need to go through a lot of material: Gemini Notebook (formerly NotebookLM). What is
verified as free, what isn't, and three exercises: [tools.md](tools.md). The exercise "Tools around me" is there too: list what they use every day (mail,
calendar, drive, spreadsheets) and for each find out what AI can do in it or whether it can be connected. Prices and limits never from memory: always the
official page together with them, with the address and date.

## Writing it down
Change files only with the Read, Edit and Write tools, never with a terminal command or a script. Insert a new row with the Edit tool right **above** the
marker, exactly in this form:
- **`my/terms.md`:** insert a new row with the Edit tool right above `<!-- NEW-TERM -->`, a tool above `<!-- NEW-TOOL -->`. A term that is already in the table
  you edit on its row (Repeated, Exercise). Row for a term (columns: Term or principle · When · In my words · Exercise · Repeated):
  `| Skill | 2027-01-12 | "A guide Claude picks up when it needs it." | yes: said when it should be used | |` Row for a tool (Tool · What I use it for · What
  can AI do in it / can it be connected? · Verified (link, date)).
- **`my/journal.md`:** in today's entry (above `<!-- NEW-ENTRY -->`), in the "what I learned" part, one word or sentence (term, principle).
- **`my/ai-limits.md`:** above `<!-- NEW-ENTRY -->`, only real AI mistakes in their work (not a practice test with a planted mistake).
- **`my/rules.md`:** above `<!-- NEW-RULE -->`, when the explanation leads to a rule of theirs for you, with the reason.
- Points: an explanation by itself is `talk`. Set the day's depth by the output as always and record it in one day's record in `my/data.js` at the end of the
  session (`CLAUDE.md`, Data and overview), not for every term.

## What not to do
- Don't lay out the whole card at once and don't write a textbook. A sentence, a comparison, an offer.
- Don't make up what the app looks like. Treat labels in the app (including those in the cards) as a hint, not a fact. If they can't see something, have them
  describe what they see: "Describe what you see and I'll tell you what to click."
- No numbers about AI without a source. The sources are with the cards and principles; any other number only with an address and date.
- Don't edit the program files, not even "just to show it".
- Don't share or publish anything; an artifact stays private until the user decides otherwise.

## Sources
The facts in the cards and principles have a source: an address with the date of verification. Levels are in the skill `ai-path`.

## Files of the skill
- [terms.md](terms.md): 13 cards (sentence, comparison, when it comes up, demonstration in the folder, mini-exercise, what to write down, source) and short
  answers for other words. Read it when you're explaining a term.
- [principles.md](principles.md): A) 11 AI-first principles with examples from the user's world, B) structure from day one, C) six habits of thinking with
  sources. Read it for the question "how would AI do it" and when you react to how they work with AI.
- [tools.md](tools.md): free learning (Gemini Notebook, formerly NotebookLM; verified 13 Dec 2026) and the exercise "Tools around me". Read it when they want
  to learn, process material or ask about other tools.
