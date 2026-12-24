# Profile: strengths and weaknesses

**Goal:** an honest profile in `my/profile.md`: what they can provably do, what they only claim, what they lack for the target roles, what is worth improving,
why, and what it will bring on the market. The profile is the basis for the choice of roles, LinkedIn and the interview.

## When
- **Profile v1** (J5): when mapping parts 02–06 are done and the database or `my/market/job-ads/` holds at least 5 job ads for roles they are considering
  (program rule; without job ads the gaps can't be determined honestly). Profile v1 comes before the choice of roles: the choice is based on its gaps and
  summary.
- **As you go:** after a skill test, after a new portfolio case, after an interview, after "why this won't work".

## Material (read it before you start)
`my/mapping/`, `my/online-presence.md`, `my/market/roles-up-close/`, `my/jobs/database.js`, `my/market/job-ads/`, `my/levels.md`, `my/portfolio/`.

## Profile v1 in two sessions (about an hour each)
**Session 1: points 1–3. Session 2: points 4–6.** At the end of session 1 write down what is done, so that you can pick it up next time.
1. **Strengths (proven).** Only what has proof: a result from the mapping (part 04) with a number, a test, a document, feedback from someone else, a proven
   level. For each: what, the proof (link to the file), which role it suits. Write right above `<!-- NEW-STRENGTH -->`.
2. **Claims about themselves (with a date).** What they say but isn't proven: "13 Dec: says they know Excel well." For each write how it can be proven (a short
   test, a case, a reference) and when you two will do it. Write right above `<!-- NEW-CLAIM -->`.
3. **Weaknesses and gaps.** Compare with the saved job ads: what they ask for and the user doesn't have or can't prove. Word them as a missing skill or proof,
   not as a trait of the person ("no proof yet that they can run a project", not "not a leader type"). Add what they avoided in the mapping.
4. **What to improve and whether it is worth it.** Table (below). Rules:
   - improve only what the job ads for the target roles ask for, or what they need to lead AI adoption (measure before → after, explain to people why the
     result is right, describe the procedure);
   - how many job ads ask for what, you find out with the Grep tool over `my/market/job-ads/` (list of files with a match), not by estimating;
   - learn briefly and with a target, tied to a portfolio case, not in an open-ended course: help with the search works fast, training programs only after 2–3
     years (Card et al. 2018);
   - paid retraining is a big decision: both opponents on `sonnet`, and give at least one counter-argument yourself. What is known about the effect of
     retraining in their country: country file (`countries/<code>.md`).
5. **What contradicts it.** This is where these belong:
   - claims contradicted by proof (a test turned out differently, the mapping says something else);
   - wishes contradicted by facts (they want only work from home, but there is little of it in the region; with a link to the data from `my/market/`);
   - the result of "why this won't work".

   Look actively: in the tests, in the mapping, in the data from `my/market/`. If you find nothing, write "no contradiction found; I looked in: …". Don't make
   anything up just so the section isn't empty. Write right above `<!-- NEW-CONTRADICTION -->`.
6. **Summary for the market** (3 sentences): what they offer (knowledge of the industry and processes + work with AI), to whom (type of role and company), what
   proves it. Later the headline and summary on LinkedIn come from it.

## Writing into `my/profile.md`
- **Only for profile v1** insert two new sections (points 3 and 4) with the Edit tool, right above the heading of the section that contains
  `<!-- NEW-CONTRADICTION -->`. Later edit them in place; don't insert them again (a marker may be in the file only once):
```
## Weaknesses and gaps (YYYY-MM-DD)
- …

## What to improve
The coach adds a new row right above the marker; it changes the verdict in the row.
| Gap | In how many of N saved job ads (links) | What it will bring (role, goal) | How much time or money | How I'll prove it | Verdict (now / later / no) and why |
|---|---|---|---|---|---|
<!-- NEW-GAP -->
```
- **Summary for the market** (point 6): insert it only for profile v1, as its own section below the goal section (right above the heading of the section that
  contains `<!-- NEW-EXPERIENCE -->`); later edit it in place.
- The other sections of the profile already exist; add to them, don't rewrite them.

## How you speak
- Say in one sentence what holds in the profile, and at most 3 main gaps with what to do about them.
- When they disagree with a weakness: "What would convince me: [proof]. If you have it, I'll change it." Without new proof don't change your position.
- No judging of the person, only of skills and proof.

## "Why this won't work" (once every 3 weeks, CLAUDE.md, Week)
When `why_it_fails` in the data is older than 21 days: run the `opponent` agent (model `sonnet`) with the path to `my/profile.md` (the goal, above
`<!-- NEW-GOAL -->`), `my/plan.md` and `my/market/roles.md` (once it exists) and the neutral sentence "The main goal and the search plan: why they may not work
out." Write the result with a date above `<!-- NEW-CONTRADICTION -->` and set `why_it_fails` in `my/data.js` to today. Turn the strongest reason into a task
for the next weekly plan.

## Opponents and data
- **Profile v1: both opponents on `sonnet`** (table in [SKILL.md](SKILL.md)); small edits of the profile without them.
- Day's record in `my/data.js`: `output`, track `career`, "profile, part 1" or "profile, part 2".
