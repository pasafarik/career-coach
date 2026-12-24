# Installing the career coach (version {VERSION}, language {LANG})

This file is read by Claude when the user pastes the sentence from the website:
"{SENTENCE}"
Follow it exactly, step by step. Speak to the user only in their language and informally (in Czech "ty", never "vy"); the lines in quotes below are already in it, say them as they are. Don't download or run anything else.
In PowerShell separate commands with a semicolon `;`, not `&&`.

## 1. Check that you're running in Claude Code on their computer
Run `echo $CLAUDECODE` (Bash) or `$env:CLAUDECODE` (PowerShell). The result must be `1` and the system (you know it from your environment) must be Windows or macOS. If the command can't be run, the result isn't `1` or
you're running in Linux (that's Cowork or the cloud), **stop** and say:
"{L_WRONG_PLACE}"

## 2. The folder {FOLDER} (the coach creates it, not the user)
The coach needs its own folder {FOLDER} in the user's home folder; otherwise their notes could be deleted together with the session.
- **The current folder is named {FOLDER}:** go on below (Contents of the folder).
- **Otherwise** (the app created a temporary folder only for this session, the path contains `scratch-workspaces`, or it's another folder): say "{L_CREATE_FOLDER}" Then:
  - create it: Bash `mkdir -p "$HOME/{FOLDER}"`; PowerShell `New-Item -ItemType Directory -Force -Path "$HOME\{FOLDER}"` (if it already exists and contains `program/VERSION`, it's their current coach: create nothing, just move
    into it);
  - move the session with the `change_directory` tool with the full path to the folder {FOLDER} and say: "{L_CONTINUE}" In the next message go on with this step in the new folder; if `install.md` isn't there, download it again with
    the same command as at the start.
  - If you don't have the `change_directory` tool (look it up through ToolSearch first, it's usually `mcp__ccd_directory__change_directory`): "{L_PICK_FOLDER}"

**Contents of the folder:** list them.
- **Empty folder** (or only this file `install.md` and hidden files): a new installation, go on with step 3.
- **There is `program/VERSION`:** an update. Read the version; if it's {VERSION}, delete `install.md`, check that the files from `program/MANIFEST` exist (something is missing → step 3), say "{L_ALREADY}" and go on with step 4 (read
  `CLAUDE.md` and the skill `start` and lead the session by them). Otherwise say "{L_NEW_VERSION}" and wait for the answer. If yes, remember the list of files from `program/MANIFEST` (the old one) and go on with step 3. Their folder
  `my/` and the file `.claude/settings.local.json` stay unchanged; they aren't in the package.
- **There is `program/VERZE`:** a coach older than 0.3.0, it can't be converted. Change and delete nothing and say: "{L_OLD}"
- **Other files:** say "{L_OTHER_FILES}" and wait for the answer; if it's not the right folder, create {FOLDER} as above.

## 3. Download and unpack the program
Tell them beforehand: "{L_PERMISSIONS}"
- **Bash tool (Mac, Windows with Git Bash):** `curl -fsSL -o coach.zip {BASE_URL}/coach-{VERSION}.zip`, then `unzip -o coach.zip -d .` (if `unzip` is missing:
  `powershell -NoProfile -Command "Expand-Archive -LiteralPath coach.zip -DestinationPath . -Force"`), then `rm coach.zip`
- **Only the PowerShell tool (Windows):** `$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -UseBasicParsing -Uri {BASE_URL}/coach-{VERSION}.zip -OutFile coach.zip`, then
  `Expand-Archive -LiteralPath coach.zip -DestinationPath . -Force`, then `Remove-Item coach.zip`
- Delete `install.md` too, if you downloaded it into the folder.
- Check that `CLAUDE.md`, `program/VERSION` (contents {VERSION}) and `program/MANIFEST` exist. If something is missing or the download fails, tell them exactly what failed and try once more; try nothing else.
- **Only when updating:** delete the files that were in the old list and aren't in the new `program/MANIFEST` (only those; never anything in `my/`). When `program/CHANGELOG.md` lists new markers or sections of templates for the new
  version, add them to their files in `my/` with the Edit tool (once, overwrite nothing).

## 4. Go on as the coach
- **New installation:** with the Read tool read the whole `CLAUDE.md`, then the whole `.claude/skills/start/SKILL.md` and what these two tell you to read before the first message (the language file and, if it exists, `languages/{LANG}/start/SKILL.md` with approved sentences), and from now on follow them in this session (skills and agents
  may not load by themselves in this session; no new session is needed). Start the first session.
- **Update:** say "{L_UPDATED}" and briefly what's new (from `program/CHANGELOG.md`, in their language). Then read `CLAUDE.md`, set `version_check` to today, assemble the overview again (new template, their data) and go on by `CLAUDE.md`.
