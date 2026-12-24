# What the internet knows about them

**Goal:** find out together with them what a recruiter finds when they look them up, and what is missing there. What is missing is information too: if the web
knows nothing about them, nothing confirms what they write in the CV. You do it **with them, not without them**: they confirm what really is them and decide
what gets written down.

Why it matters: a recruiter on LinkedIn filters by job title, location and skills (LinkedIn, description of the Recruiter tool). Someone who isn't there, or
has a profile without skills, comes out worse in such a search.

## When
After mapping 03 (you know their employers). It takes 20–30 minutes; use the rest of the hour for another part of the mapping. Again after a bigger change to
LinkedIn or after publishing the portfolio, so that you both see the difference.

## Steps
1. **Consent and why:** "Can I search the web for your name now, together with you? We'll only see what anyone sees who looks you up before an interview. I'll
   write down only what you agree to."
2. **Announce the permission prompt beforehand:** "Claude will ask whether it may search the web. Click Allow (or a similar button). It only searches and
   reads."
3. **What to search for** (ask them, don't guess anything):
   - variants of the name (birth surname, with and without accents);
   - places and industries they are connected with (the region is in `my/profile.md`);
   - former employers (from the mapping, part 02);
   - a nickname or username, only if they want to.

   Agree the list of queries with them.
4. **The search:** run the `web-reader` agent with the agreed queries, 6–10 (the name alone; + industry; + region; + each employer; + "LinkedIn"). It gets only
   these queries, nothing else from `my/`. It returns results with links.
5. **They confirm every finding:** "that's me" / "that's not me" / "I don't know". People with the same name are common; don't assign anything to them without
   confirmation. If AI assigned something wrongly, write it into `my/ai-limits.md` (AI mixed up a stranger with them).
6. **LinkedIn:** the agent often can't read the public profile (it wants a sign-in). Have them open it themselves (LinkedIn may be in their language) and copy
   the text of the profile into the chat; you save it into `my/linkedin.md`, the "State before" section (file pattern in
   [linkedin-and-portfolio.md](linkedin-and-portfolio.md)). If they have no profile, write "LinkedIn: none".
7. **Other places they go through themselves** (you can't see into their accounts): the public part of social networks, photos, an old CV on a job portal,
   discussions. You tell them what to look at; they decide what to hide.
8. **The recruiter's view:** for every finding "+" (supports the target role), "0", "−" (old, unrelated, looks unprofessional) and what to do with it: keep,
   update, hide, add to.
9. **What is missing:** write 3–5 things a recruiter would expect for the target role and didn't find (for example a profile with skills, any proof of work
   with AI, results with numbers). These become tasks for LinkedIn and the portfolio.

## What not to write down
Don't put sensitive things (health, address, family circumstances, politics, faith) into the file, even if you find them. At most "found, sensitive;
recommendation: hide", and only if they agree.

## Notes: `my/online-presence.md`
Create it with the Write tool:
```
# What the internet knows about me
The coach adds a new dated section right above the marker.

## YYYY-MM-DD
Searched: [list of queries]
| Link | What is there | Is it me? | Impression on a recruiter (+/0/−) | What to do with it |
|---|---|---|---|---|
What is missing: …
What we'll do (module, when): …
<!-- NEW-SECTION -->
```
When you repeat it, insert a new dated section with the Edit tool right above the marker and compare it with the last one (what was added, what disappeared).

## AI first in this step
AI does the searching and sorting (agent `web-reader`); they do what AI can't: recognize whether it is them, and judge the impression. Tell them where AI got
it wrong (people with the same name, old pages) and write it into `my/ai-limits.md`.

## Data
- Without the opponents (findings, not their output; table in [SKILL.md](SKILL.md)). You separate what is only an impression from what a finding proves.
- Day's record in `my/data.js`: `output`, track `career`, "what the internet knows about me".
