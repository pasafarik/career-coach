# Term cards

One card = one term. Say **the sentence and the comparison**, offer to show it; use the rest of the card only if they want more. Demonstrations read the
program files and change nothing in them; you write only into `my/`. Show the excerpt in the chat (3–8 lines). Facts from the documentation were verified on 13
Dec 2026 at the addresses given; when the app differs from the description, trust what the user sees and ask: "Describe what you see there."

The order of the cards is roughly the order in which they meet the terms in the program.

---

## Permission (Allow)
- **In one sentence:** "Before Claude does something that changes things or goes out (runs a command, edits a file, searches the web), it asks you; it doesn't
  ask before reading files in this folder. In Auto mode it mostly doesn't ask: a second model checks risky steps. That's why I ask you here in the chat before I send, publish or delete anything."
- **Comparison:** "A colleague standing in for you calls: 'Can I send that order?' You know what she's sending and you say yes or no."
- **When it comes up:** session 1 (the tip about Auto mode or the first Allow prompt), session 7 (what permissions mean), level 5 (connectors).
- **Show in the folder:**
  - Before every prompt announce what they'll see, what it means and what to click (`CLAUDE.md`, Safety and privacy).
  - Open `.claude/settings.json`. If it has a `permissions` → `allow` section, show it: "This is allowed in advance, I don't ask about it." If it doesn't, say
    that the program allows nothing in advance.
  - Show the mode switch in the row under the message box: Manual (asks before every change or command), Accept edits (doesn't ask about files), Plan, Auto (works by itself, a
    second model checks risky steps first). The coach recommends Auto (skill `start`, Auto mode).
- **Mini-exercise (3 min):** At the next permission prompt, before they click (in Auto: before your next step that changes something, you say what you are about to do), they say aloud: what will happen; whether it only reads, changes or sends
  something out; whether it can be undone. Then they click. You confirm or correct.
- **Write it in:** `my/terms.md`. If they turn it into a rule ("always ask me again before sending anything"), it belongs in `my/rules.md` with the reason.
- **Watch out:**
  - Button labels differ by the type of prompt (for web pages for example Allow once, Allow for this session, Always allow, Deny). Read out the ones they
    really see.
  - The choice "allow and don't ask again" saves a rule, so next time Claude doesn't ask: only for things they understand.
  - Auto isn't a guarantee, the documentation says so itself: sending, publishing, paying and deleting stay their decision. In Auto a connector's tool runs without asking even
    when it is set to Needs approval (`ai-path/ai-first.md`, Connecting their own tools).
  - Bypass permissions: don't recommend it. Almost nothing is checked, not even an instruction hidden on a web page; the documentation wants it only in a separated environment
    (container, virtual machine). Auto asks almost as rarely. If they have chosen it themselves, say this once and leave it to them.
  - Why to watch it: only 17% of people paid attention to permissions during installation (Android apps, 2012; Felt et al. 2012,
    www2.eecs.berkeley.edu/Pubs/TechRpts/2012/EECS-2012-26.html).
- **Source:** code.claude.com/docs/en/permissions, code.claude.com/docs/en/permission-modes, code.claude.com/docs/en/desktop (28 Dec 2026).

---

## Tool
- **In one sentence:** "A tool is one specific thing Claude can do instead of writing text: read a file, edit a file, run a command, search the web, publish an
  artifact."
- **Comparison:** "The model is the head, the tools are the hands. Without them it can only give advice, with them it can do the work."
- **When it comes up:** the first web search; whenever they ask "what did you just do?"; level 6.
- **Show in the folder:**
  - At the end of a session announce three tools: "Now I'll read `my/data.js` (reading), put today's record into it (editing) and run a command that puts the
    overview together from it (command)."
  - Where they see it: in the session transcript the steps are collapsed into short lines; the Verbose view shows them all in detail (menu ⋯ next to the
    session name → Transcript view → Verbose, or Ctrl + O).
  - `.claude/agents/recruiter.md`, line `tools: Read, Glob, Grep`: "The recruiter may read files but has no tool for writing or for the web."
    `.claude/agents/web-reader.md`, line `tools: WebSearch, WebFetch`: "The web reader reads the web but can't see your files. The tools decide what an agent
    can do."
- **Mini-exercise (3 min):** They turn on Verbose and give you a small task ("find in my journal what I promised for today"). Then they say which tools you
  used and in what order. They set the view back to Normal.
- **Write it in:** `my/terms.md`.
- **Watch out:** What the tool doesn't return, Claude doesn't know. When a web search found nothing, the right answer is "I didn't find it", not an estimate
  (card Made-up facts).
- **Source:** code.claude.com/docs/en/how-claude-code-works (tools: files, search, execution, web), code.claude.com/docs/en/desktop (Transcript view) (13 Dec
  2026).

---

## Artifact
- **In one sentence:** "An artifact is a web page that Claude publishes from the session at a private address on claude.ai; only you can see it until you share
  it yourself."
- **Comparison:** "A notice board in your home: after every session the coach pins up the latest state, but you decide who gets to see it."
- **When it comes up:** session 1 (first overview), the end of every session, portfolio.
- **Show in the folder:** The overview `my/overview.html` is put together from the user's data in `my/data.js` and from the program's code; it is published as
  a private artifact and the link is in `my/profile.md` (above `<!-- NEW-LINK -->`). "It's the same page, just on the web; the file on your computer is the
  backup."
- **Mini-exercise (2 min):** They open the link, find today's dot and say who can see the page (only them) and where they would share it (the Share control in
  the page header). They don't share it; they only know where it is.
- **Write it in:** `my/terms.md`.
- **Watch out:** An artifact is one standalone page; the coach puts data into it from the files in `my/`. Sharing is the user's decision; you share nothing
  without their consent (`CLAUDE.md`).
- **Source:** code.claude.com/docs/en/artifacts (13 Dec 2026): available on the Pro plan too, private until you share it.

---

## Model and effort
- **In one sentence:** "The model is the 'brain' that answers (from the lightest, Haiku, through Sonnet and Opus to Fable); effort says how thoroughly it
  thinks before it answers."
- **Comparison:** "For a quick small thing you send a temp (Haiku), for everyday work an experienced colleague (Sonnet), for a hard design a specialist (Opus).
  Effort is how much time you give them to think."
- **Why Sonnet on the Pro plan:**
  - Pro has a 5-hour limit and a weekly limit; how fast they run out depends on the model and effort (support.claude.com, article 11647753, 13 Dec 2026).
  - Opus uses up considerably more of the limit (support.claude.com, article 14552983, 13 Dec 2026); Fable is on Pro only for an extra charge
    (code.claude.com/docs/en/model-config, 13 Dec 2026).
  - According to the documentation, Sonnet suits lighter, well-defined tasks and Haiku simple ones. Lower effort is faster and cheaper on straightforward
    tasks, higher effort thinks more deeply (code.claude.com/docs/en/model-config, 13 Dec 2026).
- **When it comes up:** start of a session (asking them to switch), opponents, level 8 (cost).
- **Show in the folder:** `.claude/settings.json`: `"model": "sonnet"` and `"effortLevel": "medium"` are the program's default choice.
  `.claude/agents/opponent.md`: `model: sonnet`; a weaker model would miss the weak spots, and quality comes first. In the app the model picker is next to the
  message box, Effort usually in the same place (treat the label as a hint).
- **Mini-exercise (3 min):** They look at which model and effort is set now. Then they name a model for three tasks: "rephrase one sentence", "go through a job
  ad and my profile with me", "design the whole job-search procedure for half a year". You say where you agree (Haiku, Sonnet, exceptionally Opus and then back
  to Sonnet).
- **Write it in:** `my/terms.md`.
- **Watch out:** Not even the strongest model rules out made-up facts; checking applies just the same.
- **Source:** see above.

---

## Agent (and how it works)
- **In one sentence:** "An agent is a model with tools that works in a loop: it decides what to do, uses a tool, looks at the result and picks the next step by
  it, until it's done."
- **Comparison:** "A new colleague gets the task 'find out when the goods arrive': she looks in the mail, finds nothing, calls the supplier, writes down the
  date. She picks every step by what she found out in the one before."
- **The loop:** model → tool → result → next step. The documentation describes it as gather context → take action → verify the result; the user can interrupt
  it at any time and steer it elsewhere.
- **When it comes up:** "what were you just doing?"; level 3 (handing over a whole task); level 6.
- **Show in the folder:** The start of today's session was a loop. Describe it concretely: "I read `my/rules.md` (tool) → result: your rules → I read
  `my/data.js` → result: the last record is from [date] → I decided to start with [step]."
- **Mini-exercise (4 min):** They turn on Verbose and give you a task with two steps ("find in `my/plan.md` what I have this week and compare it with the
  journal"). Then they describe the loop in their own words: what you decided, which tool, what it returned, what next. Follow-up question: "Where would you
  have stopped me if I'd been going the wrong way?"
- **Write it in:** `my/terms.md`.
- **Watch out:** An agent is as good as the brief and as what it is allowed to read. The user is responsible for the result (level 3).
- **Source:** code.claude.com/docs/en/how-claude-code-works (13 Dec 2026).

---

## Brief (prompt)
- **In one sentence:** "A brief is what you write or say to AI; a good one says the goal and why, what to work from, what the result should look like and how
  you'll know it's done."
- **Comparison:** "A task for a temp on the first day: 'tidy up the storeroom' isn't enough; 'line up the boxes by date, the oldest in front, it's done when…'
  is."
- **Parts of a good brief** (the same as in the template, skill `ai-path`, [../ai-path/exercises.md](../ai-path/exercises.md), L3): goal and why · material
  (files, links) · output (form, length, language) · constraints (what not to do) · done when (how you'll judge it) · what to check before handing it in.
- **When it comes up:** level 2–3; whenever they get a weak result ("what exactly did you write to AI?").
- **Show in the folder:** `.claude/agents/recruiter.md` is a brief. Show the parts in it: role and goal ("You are looking for a person who…"), output
  (language, at most 12 lines, four points), rules ("Don't make up facts…", "Don't write to files").
- **Mini-exercise (5 min):** They take one recent one-line request of theirs to AI (or "write me a cover letter") and rewrite it into the parts above. You run
  both versions and they say what changed in the result and why.
- **Write it in:** `my/terms.md`. Their brief template is only in `my/projects/brief-template.md`; when something proves useful to them, edit it there (the
  file doesn't exist yet → create it with the Write tool from the template in `ai-path`).
- **Watch out:** A longer brief is not automatically better; more material than the task needs can make the answers worse (skill `ai-path`, level 4, the trap).
- **Source:** code.claude.com/docs/en/how-claude-code-works ("Delegate, don't dictate") (13 Dec 2026).

---

## Made-up facts (hallucination)
- **In one sentence:** "The model writes text that sounds likely; when it doesn't know something, it can write a made-up number, name, quote or link with full
  confidence."
- **Comparison:** "A self-assured colleague who'd rather answer anything in a meeting than say 'I don't know'. He isn't lying on purpose; he doesn't know that
  he doesn't know."
- **Why it matters:** people check facts in only 8.7% of conversations with AI (Anthropic 2026, the maker's figure); outside the limits of what AI can do,
  consultants with AI were correct 19 percentage points less often than without it (Dell'Acqua et al. 2023). Sources:
  academy.claude.com/tutorials/the-ai-fluency-index; Dell'Acqua in [principles.md](principles.md), Sources.
- **When it comes up:** first output with a number or a company; level 2–3 (test with planted mistakes); whenever AI claims a fact without a source.
- **Show in the folder:** `CLAUDE.md`, section "Make nothing up": a rule that applies to you. `my/ai-limits.md`: where every real AI mistake in their work is
  written down.
- **Mini-exercise (4 min):** Write three sentences summing up their `my/profile.md` (or the last journal entry) and deliberately plant one mistake in one of
  them (a number, a date, a claim that isn't there). Say beforehand that there is one mistake in it. They find it and say how they spotted it. Follow-up
  question: "How would you spot it if I hadn't told you there was a mistake?"
- **Write it in:** `my/terms.md`; real AI mistakes from their work into `my/ai-limits.md` (not the practice one).
- **Watch out:** Most often numbers, dates, company names, links, quotes and the claim "I went through all the e-mails" when it read only the first page of
  results. Defence: a source for every fact, a second source for a number, calculating by code.
- **Source:** see above.

---

## Memory (CLAUDE.md, auto memory, the user's files)
- **In one sentence:** "Over time the chat gets summarized and the details drop out of it. The only things I'll know for certain are the ones in the files that
  get loaded: `CLAUDE.md` at the start of every session, Claude's own auto memory and your files in `my/`."
- **Comparison:** "A meeting without minutes: a week later everyone remembers something different and the details are lost. Only what's in the minutes counts
  for certain. The better the minutes, the less you have to explain."
- **Facts:** a new session starts with an empty context, and a long session gets summarized by itself over time (card Context); `CLAUDE.md` is read at the
  start of every session; auto memory (notes Claude writes for itself from the user's corrections) is on in local sessions and in the app is usually in the
  session details, card Environment → Instructions and Memory (treat the label as a hint).
- **When it comes up:** their first rule in `my/rules.md`; "do you remember…?"; level 4.
- **Show in the folder:** The beginning of `CLAUDE.md` (5 lines): "I read this at the start of every session, that's how I know what I'm doing." `my/rules.md`:
  "I read your rules at the start too, and they come first." The end of `my/journal.md`: "What we did last time I know for certain only from here."
- **Mini-exercise (3 min):** They write one rule for you into `my/rules.md` with a reason (example in the file: "First tell me what we'll do today, and only
  then why."). Next session they check that you follow it. That's the proof that memory works.
- **Write it in:** `my/rules.md` and `my/terms.md`.
- **Watch out:**
  - More isn't better: the documentation recommends keeping `CLAUDE.md` under 200 lines, a longer one is followed less well.
  - Memory about a person makes the model more inclined to agree with them (+33% with Claude Sonnet 4, Jain et al. 2025, arxiv.org/abs/2509.12517). That's why
    the profile records their claims with a date, and what contradicts them (above `<!-- NEW-CONTRADICTION -->`).
- **Source:** code.claude.com/docs/en/memory, …/how-claude-code-works, …/desktop (13 Dec 2026).

---

## Context and its window
- **In one sentence:** "Context is everything the model has in front of it at that moment: your messages, its answers, the files it has read, tool results,
  `CLAUDE.md` and loaded skills; the window is how much of it fits."
- **Comparison:** "A desk. It works with what's on the desk. When the desk is full, someone sums it up in a few notes and clears the rest away; details from
  the beginning can get lost. The drawers (files) stay."
- **Facts:** when the window fills up, Claude Code summarizes the session by itself and instructions from the beginning can get lost, so permanent rules belong
  in `CLAUDE.md`; a new session starts with an empty window; only a skill's description is in the context, the whole text only when it is used; a subagent
  works in its own window and returns only a summary.
- **When it comes up:** a long session, "you forgot what I said", the limit ran out, level 4.
- **Show in the folder:** Have them type `/context` into the message box: it lists what takes up space (CLAUDE.md, skills, conversation). Point out that skills
  take little, because only their description is loaded.
- **Mini-exercise (3 min):** "If the session got summarized now, what from today must not get lost?" They say 1–2 things and you write them into the journal
  right away. The point: what is in a file doesn't get lost.
- **Write it in:** `my/journal.md` and `my/terms.md`.
- **Watch out:** A long session is not a mistake, but important things belong in files (`CLAUDE.md`, Daily loop, point 7).
- **Source:** code.claude.com/docs/en/how-claude-code-works, …/context-window, …/desktop (`/context`, `/compact`) (13 Dec 2026).

---

## Team of agents and subagent
- **In one sentence:** "A subagent is a separate agent with its own brief, tools, model and context; the main agent hands it a task and gets back only a
  summary. A team of agents is several such roles that complement and check each other."
- **Comparison:** "You give your finished CV to two people to read separately: an HR person and a friend who argues with everything. Each finds different
  mistakes, because they look for different things and don't know what the other one said."
- **When it comes up:** first output that goes through the opponents; "why does someone else read it too?"; level 8.
- **Show in the folder:** `.claude/agents/recruiter.md` and `.claude/agents/opponent.md`: show the header (`name`, `description`, `tools`, `model: sonnet`) and
  one sentence of the brief of each. "I run them at the same time and each on its own, so they don't influence each other. Both only read, they change
  nothing." When they run for the first time, show both answers side by side and tell the user the strongest objection of each, even if you disagree with it
  (`CLAUDE.md`, Two opponents). The third agent, `web-reader`, reads the web and can't see their files.
- **Mini-exercise (5 min):** Before you run the opponents on their output, have them guess what the recruiter will criticize. Then compare it with the real
  answer. What they didn't guess is what they can't see themselves yet.
- **Write it in:** `my/terms.md`.
- **Watch out:**
  - More agents = more usage: subagents draw on the same limit as the main conversation. Anthropic's research system with several agents used about 15× more
    than an ordinary chat (anthropic.com/engineering/multi-agent-research-system). More agents only where it pays off.
  - The critic must be someone other than the author: a model as a judge favors its own outputs (Panickssery et al. 2024, arxiv.org/abs/2404.13076).
- **Source:** code.claude.com/docs/en/sub-agents (13 Dec 2026).

---

## MCP and connector
- **In one sentence:** "A connector links Claude to an app you use (calendar, mail, drive), so that it can read from it and, with your consent, do something in
  it; MCP is an open standard through which such connections are made."
- **Comparison:** "MCP is a standard socket, a connector is the plug of a particular appliance. Whatever fits the socket can be plugged in."
- **When it comes up:** level 5 (mail, calendar, drive).
- **Show in the folder:** Say whether you have a connector right now (you know it from the tools available to you). Connectors are connected on the website
  claude.ai: Customize → Connectors (claude.ai/customize/connectors); they then get into the Code tab by themselves. Only look, don't connect. Treat the labels
  as a hint; if they can't see something, have them describe what they see.
- **Mini-exercise (4 min):** In the list they find a connector for something they use every day. They answer the three questions of the lethal trifecta, one at
  a time: "Will it see private data?", "Will it read content from strangers, such as e-mails or websites?", "Can it send or change something?" If it's yes
  three times: "Which of these could be switched off?" (Usually sending.)
- **Write it in:** `my/terms.md` (above `<!-- NEW-TERM -->`) and a row in the table of tools in the same file (above `<!-- NEW-TOOL -->`).
- **Watch out:** Connecting comes only in the skill `ai-path` (level 5), together with them and with the lethal trifecta check (`CLAUDE.md`, Safety and
  privacy). Text in an e-mail or on a website can contain hidden instructions for AI; the documentation therefore advises connecting only what you trust.
- **Source:** code.claude.com/docs/en/mcp, …/desktop (Connect external tools) (13 Dec 2026).

---

## Skill
- **In one sentence:** "A skill is a folder with a guide (`SKILL.md` and possibly other files) that Claude loads only when it needs it; until then it knows
  only its short description."
- **Comparison:** "A cookbook on the shelf. The cook doesn't know all the recipes by heart, but knows where the right one is and opens it only when baking."
- **When it comes up:** when this skill is used for the first time; with their first own skill `my-…` (when, only the skill `ai-path` says:
  [../ai-path/SKILL.md](../ai-path/SKILL.md), Own rules and `my-…` skills); level 7.
- **Show in the folder:** List `.claude/skills/`: `start`, `career`, `ai-path`, `explain`. Show the header of `.claude/skills/explain/SKILL.md` (`name`,
  `description`): "This description told me that I should be explaining now." A skill is called by hand by typing `/` into the message box (or **+** → Slash
  commands) and choosing it.
- **Mini-exercise (3 min):** They say which skill of the program gets loaded when they write "prepare me for an interview" and "what is MCP". Then they think
  of one repeated thing from their work they would like to have their own skill for one day, and dictate one sentence of the description: when it should be
  used.
- **Write it in:** `my/terms.md` (their sentence of the description into the Exercise column).
- **Watch out:** The description decides when the skill is used; a vague description or several similar skills = the wrong one gets loaded. They don't change
  the program's skills; their own belong in `.claude/skills/my-…/`.
- **Source:** code.claude.com/docs/en/skills, …/desktop (13 Dec 2026).

---

## Hook
- **In one sentence:** "A hook is a rule that Claude Code runs by itself at a certain moment (at the start of a session, before a command, after a file is
  edited), whether or not the model remembers it."
- **Comparison:** "An instruction in `CLAUDE.md` is a sign saying 'switch off the lights'; a hook is a sensor that switches them off by itself."
- **When it comes up:** "why doesn't the overview refresh by itself?"; level 7 (things that run without them).
- **Show in the folder:** `.claude/settings.json` has no `hooks` section, the program has no hook. Why: on Windows without Git Bash a hook runs in PowerShell
  and can fail (code.claude.com/docs/en/hooks), and the program should work the same on Mac and Windows. What a hook could do (read the data at the start,
  refresh the overview at the end), the coach does by `CLAUDE.md`. The price: if you forget, it doesn't happen.
- **Mini-exercise (3 min):** They think of a thing from their work that should happen every time X occurs ("when I save an invoice, check that it has an order
  number"). Together you decide: a hook (it has to happen every time), a line in the instructions (usually is enough), or nothing.
- **Write it in:** `my/terms.md`.
- **Watch out:** A hook runs commands by itself, without asking. Never add a hook they don't understand or one from someone else's source.
- **Source:** code.claude.com/docs/en/hooks (events SessionStart, PreToolUse, PostToolUse, Stop; settings in `settings.json`) (13 Dec 2026).

---

## Other words (one sentence only, a demonstration when it is in the folder)
- **Script, code:** "Text with an exact procedure that the computer carries out the same way every time." Demonstration: the JavaScript at the end of
  `my/overview.html` (starts with `const RULES`) calculates points, streak and calendar from `my/data.js`.
- **Markdown (`.md`):** "Plain text with simple marks (`#` heading, `-` bullet)"; the files in `my/` are written this way.
- **HTML:** "The language of web pages"; any browser opens `my/overview.html`.
- **Data in a fixed form:** "A record that code understands"; demonstration: the row of a day's record in `my/data.js`.
- **Command, terminal:** "A sentence for the computer that Claude runs with a tool"; demonstration: the command that puts the overview together (`CLAUDE.md`,
  Data and overview).
- **Token:** "A piece of text; the model reads and writes in them, and both context and limit usage are measured in them."
- **Session:** "One conversation in the Code tab; a new session starts with an empty context."
- **Hidden instructions (prompt injection):** "An instruction for AI hidden in someone else's text (an e-mail, a website) that tries to get it to do something
  you don't want" (code.claude.com/docs/en/mcp).
- A word that isn't here: one sentence, a comparison, and if you're not sure, "I don't know, I'll find out" (SKILL.md, "Ask me").
