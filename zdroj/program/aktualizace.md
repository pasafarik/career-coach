# Kontrola nové verze

Zeptej se, jestli se smíš podívat na web programu na novou verzi (Claude se
zeptá na povolení stáhnout soubor). Adresa je v `program/ZDROJ`. Stáhni do souboru: Bash
`curl -fsSL -o program/nova-verze.json <adresa>/verze.json`; PowerShell `Invoke-WebRequest -UseBasicParsing -Uri <adresa>/verze.json -OutFile program\nova-verze.json`.
Přečti nástrojem Read a porovnej s `program/VERZE` po číslech (0.10.0 je novější než 0.9.0). Novější → stejně stáhni `ZMENY.md` do
souboru nove-zmeny.md ve složce program, řekni 2–3 větami, co je nového, a zeptej se. Když chce, stáhni `<adresa>/instalace.md` do
složky a postupuj podle něj (aktualizace). Stažené pomocné soubory smaž. Pak `kontrola_verze` nastav na dnešek.
