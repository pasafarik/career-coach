# Instalace kariérního kouče (verze {VERZE})

Tenhle soubor čte Claude, když uživatelka vloží větu z webu:
„{VETA}“
Postupuj přesně podle něj, krok po kroku. Mluv s ní česky a tykej jí. Nic dalšího nestahuj a nespouštěj.
V PowerShellu odděluj příkazy středníkem `;`, ne `&&`.

## 1. Ověř, že běžíš v Claude Code na jejím počítači
Spusť `echo $CLAUDECODE` (Bash) nebo `$env:CLAUDECODE` (PowerShell). Výsledek musí být `1` a systém (víš ho ze
svého prostředí) musí být Windows nebo macOS. Když příkaz nejde spustit, výsledek není `1` nebo běžíš v Linuxu
(to je Cowork nebo cloud), **zastav se** a řekni:
„Kouč běží jen v aplikaci Claude v záložce **Code** na tvém počítači. Nahoře klikni na záložku Code, pak na + New
a vlož tam stejnou větu znovu.“

## 2. Složka Kariera (zakládá ji kouč, ne ona)
Kouč potřebuje vlastní složku Kariera v její domovské složce; jinak by se její poznámky mohly smazat spolu se sezením.
- **Aktuální složka se jmenuje Kariera:** pokračuj níž (Obsah složky).
- **Jinak** (aplikace vytvořila dočasnou složku jen pro tohle sezení, v cestě je `scratch-workspaces`, nebo je to
  jiná složka): řekni „Založím ti složku Kariera ve tvé domovské složce a přesunu se do ní. Claude se zeptá na
  povolení vytvořit složku a pak na přesun; obojí povol (Allow).“ Pak:
  - založ ji: Bash `mkdir -p "$HOME/Kariera"`; PowerShell `New-Item -ItemType Directory -Force -Path "$HOME\Kariera"`
    (když už existuje a je v ní `program/VERZE`, je to její dosavadní kouč: nic nezakládej, jen se do ní přesuň);
  - přesuň sezení nástrojem `change_directory` s plnou cestou ke složce Kariera a řekni: „Až přesun potvrdíš, napiš
    ‚pokračuj‘.“ V další zprávě pokračuj tímhle krokem v nové složce; když tam `instalace.md` není, stáhni ho znovu
    stejným příkazem jako na začátku.
  - Když nástroj `change_directory` nemáš (nejdřív ho vyhledej přes ToolSearch, bývá jako `mcp__ccd_directory__change_directory`): „Klikni na + New, pod polem na zprávu vyber složku Kariera (je ve tvé
    domovské složce) a vlož větu z webu znovu.“
**Obsah složky:** vypiš ho.
- **Prázdná složka** (nebo jen tenhle soubor `instalace.md` a skryté soubory): nová instalace, pokračuj krokem 3.
- **Je tam `program/VERZE`:** aktualizace. Přečti verzi; když je {VERZE}, smaž `instalace.md`, ověř, že soubory z
  `program/MANIFEST` existují (něco chybí → krok 3), řekni „Kouče už máš, jdeme dál“ a pokračuj krokem 4 (přečti `CLAUDE.md` a skill
  `zacatek` a veď sezení podle nich).
  Jinak jí řekni, co je nového (přečti `program/ZMENY.md` po rozbalení; teď stačí „vyšla verze {VERZE}“), a zeptej
  se, jestli aktualizovat. Když ano, ulož si seznam souborů z `program/MANIFEST` (starý) a pokračuj krokem 3.
  Její složka `moje/` a soubor `.claude/settings.local.json` zůstanou beze změny; v balíčku nejsou.
- **Jiné soubory:** zeptej se, jestli je to správná složka; když ne, založ Kariera jako výš.

## 3. Stáhni a rozbal program
Předem jí řekni: „Teď se tě Claude několikrát (asi čtyřikrát, při aktualizaci víckrát) zeptá na povolení: stáhnout
program z webu, rozbalit ho do téhle složky, smazat stažený balíček a při aktualizaci staré soubory programu. Pokaždé klikni na povolení (Allow). Program je sada textových souborů;
nic se neinstaluje a instalace nic z tvého počítače neodesílá.“
- **Nástroj Bash (Mac, Windows s Git Bash):** `curl -fsSL -o kouc.zip {WEB_URL}/kouc-{VERZE}.zip`, pak `unzip -o kouc.zip -d .` (když
  `unzip` chybí: `powershell -NoProfile -Command "Expand-Archive -LiteralPath kouc.zip -DestinationPath . -Force"`), pak `rm kouc.zip`
- **Jen nástroj PowerShell (Windows):**
  `$ProgressPreference='SilentlyContinue'; Invoke-WebRequest -UseBasicParsing -Uri {WEB_URL}/kouc-{VERZE}.zip -OutFile kouc.zip`,
  pak `Expand-Archive -LiteralPath kouc.zip -DestinationPath . -Force`, pak `Remove-Item kouc.zip`
- Smaž i `instalace.md`, pokud jsi ho do složky stáhl.
- Zkontroluj, že existují `CLAUDE.md`, `program/VERZE` (obsah {VERZE}) a `program/MANIFEST`. Když něco chybí nebo
  stažení selže, řekni jí přesně, co selhalo, a zkus to ještě jednou; nic jiného nezkoušej.
- **Jen při aktualizaci:** soubory, které byly ve starém seznamu a v novém `program/MANIFEST` nejsou, smaž
  (jen ty; nikdy nic v `moje/`). Když `program/ZMENY.md` u nové verze vyjmenuje nové značky nebo oddíly šablon,
  doplň je do jejích souborů v `moje/` nástrojem Edit (jednou, nic nepřepisuj).
- **Jen při aktualizaci z 0.1.0:** když je ve složce moje soubor data.html a ještě tam není `moje/data.js`: přečti ho
  nástrojem Read, vytvoř `moje/data.js` nástrojem Write se stejným obsahem bez prvního řádku `<script>` a bez
  posledního řádku `</script>`, za řádek `"kontrola_verze": …,` přidej `"faze2_od": "",`, `"brana": "",`,
  `"vyhodnoceni": "",` a `"minuty": 0,` (čtyři nové řádky). Spočítej řádky s `"datum"` ve starém
  a novém souboru; teprve když počty sedí, starý data.html smaž (Bash `rm`, PowerShell `Remove-Item`) a slož přehled příkazem z
  `CLAUDE.md`.
- **Jen při aktualizaci z 0.1.0, kde v programu je:** přečti celý `moje/denik.md`, řekni jí, co podle něj už máte, a po jejím potvrzení
  zapiš nad značku „Přechod na 0.2.0“ a hotová témata novými názvy: vyprávění = „Téma: seznámení“, průzkum A = „Téma: jak používáš AI“,
  průzkum B a C = „Téma: kde jsi s AI“. Když chybí `moje/projekt/problemy.md`, založ ho podle skillu `ai-cesta`, projekty.md. Zmapování
  a kontakty nech, použijí se ve fázi 2.

## 4. Pokračuj jako kouč
- **Nová instalace:** nástrojem Read přečti celý `CLAUDE.md` a pak celý `.claude/skills/zacatek/SKILL.md` a od teď
  se jimi v tomhle sezení řiď (skilly a agenti se v tomhle sezení nemusí načíst sami; nové sezení netřeba).
  Začni prvním sezením.
- **Aktualizace:** řekni „Hotovo, máš verzi {VERZE}“ a krátce, co je nového (z `program/ZMENY.md`). Pak přečti `CLAUDE.md`, nastav `kontrola_verze` na dnešek, slož přehled znovu (nová šablona, její data) a pokračuj podle `CLAUDE.md`.
