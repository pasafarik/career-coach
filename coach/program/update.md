# Checking for a new version

Ask whether you may look on the program's website for a new version (Claude will ask for permission to download a file). The address is in `program/SOURCE`.
Download it into a file: Bash `curl -fsSL -o program/new-version.json <address>/version.json`; PowerShell
`Invoke-WebRequest -UseBasicParsing -Uri <address>/version.json -OutFile program\new-version.json`. Read it with the Read tool and compare it with
`program/VERSION` by numbers (0.10.0 is newer than 0.9.0). Newer → download `CHANGELOG.md` the same way into the file new-changelog.md in the folder program,
say in 2–3 sentences what's new, and ask. If they want it, download `<address>/install.md` into the folder and follow it (update). Delete the downloaded helper
files. Then set `version_check` to today.
