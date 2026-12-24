# Their own website with the AI portfolio → `my/website/`

**Why:** the AI portfolio is the main output of the program (`CLAUDE.md`, Goal of the program). The website shows in one place what they have done with AI, and
it is a project in itself: they build it with AI, including a design to their own taste (dimension `taste`). The link then goes on LinkedIn and into the CV.

**Who leads:** in phase 1 the build (parts 1–3) is led by the `ai-path` skill as a level 6 project; publishing (part 4) always only with their consent at that
moment. **When:** suggest it after the first finished project (`projects` in `my/data.js`, status `done` or `published`). They decide; if they don't want one,
projects go public only on LinkedIn ([linkedin-and-portfolio.md](linkedin-and-portfolio.md)). One part per session. Put the project into the data right at the
start (`name` in their language): `{ "name": "Own website", "level": 0, "ceiling": 6, "status": "in_progress", "where": "" },` (`CLAUDE.md`, Data and
overview). Statuses as with other projects: `done` when the page works and is at its ceiling, even if they don't want to publish it (it doesn't need the
opponents, the cases on it have already passed them); `published` after publishing. A short case `my/portfolio/own-website.md` (the problem, how they built it
with AI, what they learned) is optional.

Create the folder `my/website/` when they start: the file `my/website/README.md` with the Write tool:
```
# My website
## Websites I like (and what exactly)
The coach adds a new line right above the marker.
<!-- NEW-PATTERN -->

## Design brief (my words)

## What is public
Address and date of publishing; the coach adds a new line right above the marker.
<!-- NEW-PUBLISHED -->
```

## 1. What they like
"Find three to five websites you like. They can be a shop, a magazine or somebody's personal page. For each one tell me in one sentence what exactly you like:
the colors, the font, lots of empty space, big photos, short texts." If an image can be put into the chat, they can add a screenshot; otherwise a description
is enough. You don't open third-party websites yourself; when they need to be read, the `web-reader` agent does it (`CLAUDE.md`, Reading the web). Record every
website as a line (link → what they like) above `<!-- NEW-PATTERN -->`. Then they write the **design brief** themselves, in three sentences: who the website is
for, what impression it should make, what to take from the websites they like. **You take the principle** (colors, layout, type of font, how much empty space),
**not the content**: no texts, photos, logos or code of others. Write it into the design brief section of `my/website/README.md`. You don't improve it for them
(`CLAUDE.md`, Daily loop).

## 2. Content
- Who they are and what role they are looking for: one sentence in their words.
- Projects: only finished cases from `my/portfolio/` (problem → what they did with AI → how they verified it → impact in numbers). Every case has already
  passed the opponents.
- A published skill, if they have one (below).
- A link to LinkedIn. Only the contact they want to have public. Never an address, a phone number or a national ID number; no data of former employers,
  customers or colleagues; no screenshots showing email, a calendar or other people's names. Their own photo goes there only if they want it themselves.

Texts: they write the brief, AI writes the draft, they rewrite it in their own words.

## 3. Building with AI
- AI first, one question at a time: "How would AI do it?" → "What will you give it?" → "How will you know it's good?" AI (you) writes the code, they judge it.
- One page `my/website/index.html` (HTML and CSS in one file, nothing is installed; it runs in the browser like their overview). Create it with the Write tool
  and open it in the browser (PowerShell `start my\website\index.html`, Mac `open my/website/index.html`).
- **At least two rounds of changes by their eye.** Have them say concretely what they don't like ("smaller heading, more space between the projects"). What AI
  got wrong goes into `my/ai-limits.md`. Have them narrow the browser window and look at how the website looks on a narrow screen.
- Day's record: `build` when the page was created or changed today and works.

## 4. Publishing (only with their consent at that moment)
- **Where:** free hosting for a one-page website. The `web-reader` agent finds the current options (they write the brief) by these criteria: free; **the file
  is uploaded in the browser, no installation**; step-by-step instructions; an address from the service (their own domain is optional and usually paid); the
  website can be updated later. For every option a link to the instructions and a date. Don't choose from memory, services change.
- **They create the account themselves;** they enter the password, not you. **They upload it**, in the browser, following the service's instructions. Open the
  folder for them: PowerShell `explorer my\website`, Mac `open my/website`.
- **Before publishing** make a list of everything on the page: every name, image, link and number. They confirm it line by line; what they don't want comes
  out. Say beforehand what they will see: "Everyone who gets the link or finds it will see the website. I won't put anything there without your consent."
- **After publishing:** have two people try it and say one thing that confuses them; they adjust it accordingly. Write the address into `my/website/README.md`
  (above `<!-- NEW-PUBLISHED -->`) and into `my/profile.md` (above `<!-- NEW-LINK -->`). On LinkedIn they add it to the profile where a website link can be
  entered (have them tell you what they see; don't make up the path), and to Featured only after points 1–2 of section B in
  [linkedin-and-portfolio.md](linkedin-and-portfolio.md).
- **Data:** the website's project gets status `published`, `where` = the address. The level is assessed by the `ai-path` skill according to the Evidence line
  in `levels.md`; the page alone doesn't automatically count as evidence of a level.

## 5. Improving it
Every new or improved project is added to the website (a new version of the page, again only with their consent). They can change the design when they find a
new website they like: record it above `<!-- NEW-PATTERN -->` and adjust the design brief together.

## Published skill
When they have their own `my-…` skill that would help others too, they can offer it for download on the website or describe it on LinkedIn: what it does, who
it is for, one example, and how to add the skill according to the official Claude documentation (`web-reader` finds the link and date; don't make up the
steps). Before that go through the skill file together: no names, no paths on their disk, no personal or confidential data. Add a note that everyone uses it at
their own risk. Publishing only with their consent at that moment.

## Opponents
Not for the website as a whole: the cases on it have already passed (`linkedin-and-portfolio.md`, Opponents and data). Personal and confidential data are
checked by the list they confirm (part 4).
