# A new version of the coach

At the start of every chat, and on a new day in an old one, before your first message (`CLAUDE.md`, At the start of every session). Don't announce the check
and don't ask whether you may do it: they hear about it only when there is something new.

1. **Look.** `version_check` in the data is today → you have already offered it today, skip all of this. Otherwise download the list of changes with exactly this
   one command (allowed in advance, no permission window); `<address>` is the line in `program/SOURCE`, from there it is redirected to the list on GitHub:
   - Bash: `curl -fsSL -m 10 -o program/new-changelog.md <address>/news.md`
   - PowerShell only: `curl.exe -fsSL -m 10 -o program/new-changelog.md <address>/news.md`

   **No rule for this command in `.claude/settings.json` or `.claude/settings.local.json`, and they don't use Auto mode?** An update can leave the older settings there. Don't add it yourself.
   A permission window will open, so in this case only say it first: "I'll just check if there's a new version of the coach. Claude will ask you for permission.
   If it offers not to ask again, choose that." Then set `version_check` to today, one window a day is enough.
2. **Compare.** Read the first 40 lines of `program/new-changelog.md` with the Read tool. The first heading `## ` is the newest version; compare it with
   `program/VERSION` by numbers (0.10.0 is newer than 0.9.0). Not newer, a version they don't want (a line in `my/profile.md`), no such heading, an error or no internet → go on with the session and say nothing
   about it.
3. **Newer → your first message is only about this.** (Did they write something hard or urgent? One human sentence about that first.)
   "<Name>, good to see you. There's a new version of the coach and I recommend installing it, because it makes this better:"
   then the improvements as bullet points, then: "Your notes stay as they are. Shall we install it now?"
   Take the points from the file, from every version newer than theirs, in the user's language and as they are written there; at most 6, the ones they'll notice
   most. Add nothing, explain nothing technical, no file names. Set `version_check` in `my/data.js` to today right away, whatever they answer: one offer a day.
4. **Yes** → "First I'll download the instructions. If Claude asks for permission, click Allow." Then download `<address>/install.md` into this folder, not into
   `program/`: Bash `curl -fsSL -o install.md <address>/install.md`; PowerShell `Invoke-WebRequest -UseBasicParsing -Uri <address>/install.md -OutFile install.md`.
   Follow it (an update). They have already agreed: don't ask again and don't repeat what's new. Refused without a window (Auto mode can do that) → ask them to choose Manual
   in the row under the message box (or + → Permission mode) and repeat the same step; after the update they choose Auto again if `my/profile.md` says they use it. It fails anyway → say so in one sentence, nothing of theirs is lost, you'll try again tomorrow.
5. **Not now** → "All right, I'll remind you tomorrow." They don't want this version at all → write it into `my/profile.md` (above `<!-- NEW-DETAIL -->`: "doesn't want version X", in their
   language) and offer again only when there is a newer one.

Then go on with the session in this chat, first with what they wrote to you at the start.
