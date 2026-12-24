# Roles up close: what people do in them and what AI does with them (J3)

**Goal:** before they choose, they should know what each job consists of, how AI helps with it and what AI takes over from it. A job title says nothing. Only
then does it make sense to look for what would suit them and why ([choosing-roles.md](choosing-roles.md)).

**6–8 sessions in total:** choosing the roles → a quick overview of all of them (points 1–2, two to three roles per session) → the 3 most interesting ones in
depth, one session per role (points 3–5). Don't wait for the conversations with people, they run alongside the app (J4).

## Which roles (one session)
6–10 roles. Sources: their experience and what they enjoyed (`my/mapping/`), directions from the goal, related roles from the list in
[choosing-roles.md](choosing-roles.md) (Where roles come from). Add at least two that wouldn't occur to them. Don't rule anything out by its title; only write
down why the role is there.

## Steps
1. **What it consists of.** The `web-reader` agent reads (they write the brief):
   - the card of the role in the official national catalogue of occupations; details: country file (`countries/<code>.md`);
   - one real job ad for the role, three for each of the three in-depth roles; save them ([market-and-companies.md](market-and-companies.md), Job ads).

   From that 8–12 tasks, with how often for each. "What does a Tuesday morning look like in this job?" What isn't in the material is "I don't know".
2. **Task by task with AI.** For each one of three: **does it alone** (a person only checks now and then) / **helps** (a person leads and is accountable) /
   **doesn't do it** (dealing with people, work on site, decisions that carry responsibility). They guess first.
3. **A trial instead of an impression** (only the 3 most interesting roles). Pick one task the role does often and really try it with AI on a made-up example:
   how long it took, what was good, what a person would have to correct. Correct point 2 by the result. Without a trial it is only an estimate; mark it as one.
4. **Three conclusions:** what is left of the role for a person; what they would do better and faster with AI than the person in that job today; **what they
   could introduce there** and how the impact would show (goal of the program).
5. **Ask a person who does the role.** The best source of all. For those three roles find someone through contacts
   ([approaching-contacts.md](approaching-contacts.md)), 20 minutes: what they did this week, what slows them down, what AI already does, what would surprise a
   newcomer. This is also the first active step towards companies.

## What we know about it (say it only if they ask)
- The indicators measure how many tasks overlap with AI, not job losses. Worldwide, one person in four is in an occupation with some overlap; the overlap is highest
  in office occupations (ILO, May 2025). Figures for one country: country file (`countries/<code>.md`).
- Automation is growing in data entry, arranging appointments and checking forms. Separable work that is easy to contract out is more likely to be replaced
  than roles where you need to know the context. The impact on overall employment is small so far (Anthropic Economic Index, December 2026; data from their own
  products, mainly the USA).
- A list of "safe" jobs doesn't follow from this. Don't promise one.

## Notes → `my/market/roles-up-close/<role>.md` (Write)
```
# [Role] (YYYY-MM-DD)
Why we're looking into it: …
| Task | How often | AI: does it alone / helps / doesn't do it | How we know (card, job ad, trial, person) |
|---|---|---|---|
Trial: [task], how long, what was good, what to correct
What is left for a person: …
What could be introduced there and how to measure the impact: …
What would / wouldn't be enjoyable about it (from "enjoyed and annoyed"): …
What we don't know yet: …
## Additions
<!-- NEW-ENTRY -->
```
- Both opponents on `sonnet` only for the three in-depth roles. Day's record `output`, "roles up close: [role]". Journal `Topic: roles-up-close` and which
  role.
- **Done when** they have cards for 6–10 roles and 3 of them have a real trial of a task; conversations with at least 2 people are added along the way. Then
  say: "Now you know what people do in those jobs. Let's build a tool that finds and breaks down positions like these by itself."
