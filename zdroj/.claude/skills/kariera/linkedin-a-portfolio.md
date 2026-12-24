# LinkedIn, CV a AI portfolio

**Cíl:** aby náborář, který hledá člověka na zavádění AI, našel konkrétní doklady: co udělala, jak to ověřila
a jaký to mělo dopad v číslech. Pořadí: **portfolio případy → dovednosti (Skills) přiřazené k projektům a zkušenostem
→ až potom 1–3 případy do Featured**. Jeden oddíl za sezení.

Co víme a co ne:
- náboráři na LinkedInu filtrují podle názvu pozice, místa a **dovedností** (LinkedIn, popis nástroje Recruiter);
  že čtou část Featured, nedokládá žádný zdroj; proto Skills první;
- výzva sdílet certifikát na LinkedInu zvýšila nové zaměstnání asi o 6 %, hlavně u lidí se slabší výchozí pozicí
  (Athey a Palikot 2024);
- že vlastní portfolio porazí životopis u netechnických rolí, nedokládá žádná studie; portfolio je doplněk,
  životopis musí zůstat čitelný klasicky (pozice, roky, praxe). Účinek si změříte sami (zobrazení profilu
  a odpovědi před zveřejněním a po něm).

## A. AI portfolio → `moje/portfolio/<krátký-název>.md`
**AI portfolio je hlavní výstup programu** (`CLAUDE.md`, Cíl programu): projekty s AI, postupně na vyšších levelech,
každý hotový venku. Projekt má v `moje/data.js` řádek v `projekty` (`CLAUDE.md`, Data a přehled): `rozpracovany`
→ `hotovy` (případ schválený a prošel oponenty) → `zverejneny` (`kde`: LinkedIn, web). Když projekt později vylepší
nebo zvedne na vyšší level, je to tentýž projekt: doplň v případu řádek „Vylepšení“ a v datech přepiš `level`.

**Případ z důkazu levelu zakládá skill `ai-cesta`** (Důkaz levelu: případ, oba oponenti; projekt je `hotovy` až na stropu).
Tady ho jen upravíš pro cílovou roli (problém jazykem role, výsledek, který má být vidět první); oponenty znovu
nepouštěj.

**Tady zakládáš jen případ mimo důkaz levelu.** Odkud:
- její vlastní projekt (co ji štvalo, zmapování část 05), který zatím nedokládá level;
- samotné hledání práce: sběr firem agentem, tabulka přihlášek, návrh pro firmu;
- práce pro někoho jiného (známá malá firma, spolek, škola): nejsilnější, protože to používají ostatní.
Když případ zároveň splní důkaz levelu, předej ho skillu `ai-cesta` a tady ho nezapočítávej.

Šablona: `moje/portfolio/_sablona-pripadu.md`. Přečti ji nástrojem Read a nový případ založ nástrojem Write jako
nový soubor `moje/portfolio/<krátký-název>.md`; šablonu neměň. Hned vlož i řádek projektu do `moje/data.js`
(`rozpracovany`, `nazev` = nadpis případu; předtím Grep, ať nevznikne druhý). Pole: problém, řešení, jak jsem ověřila, kdo to
používá, **dopad v číslech (před → po, jak změřeno)**, co jsem se naučila, level.

**Píše ho ona, jejími slovy;** ty hlídáš strukturu a čísla a doptáváš se.

**Dopad v číslech, jak měřit** (jádro cíle programu; bez toho případ nekončí):
1. Před začátkem urči měřítko: čas na jeden běh, počet chyb na N položek, peníze.
2. „Před“ změř ručně na 2–3 bězích (stopky, počítání chyb). Zapiš, jak.
3. „Po“ změř stejně.
4. Neměřeno = napiš „neměřeno“ a plán, jak to změřit. Odhad nikdy nevydávej za změřené číslo.
Ptej se: „Jak víš, že je to rychlejší? Kolikrát jsi to měřila?“

**Na co se ptáš a co hlídáš:**
- Problém jazykem cílové role (jak by ho řekl vedoucí týmu), ne technicky.
- Řešení krok po kroku, srozumitelně pro náboráře; nástroje jmenovitě (Claude Code, tabulka, konektor na poštu).
- Ověření konkrétně: co kontrolovala, jakou chybu AI chytila (odkaz na `moje/hranice-ai.md`).
- **Důvěrné věci ven:** žádná data bývalých zaměstnavatelů, zákazníků ani kolegů. Vlastní nebo veřejná data,
  nebo anonymizovaně.
- V K6 natrénujte 2 případy jako odpověď na pohovoru (každý do 3 minut), zapište je do `moje/prace/o-mne.md`, oddíl Ukázky, a datum
  s délkou na řádek „Řekla nahlas“ ([pohovor-nanecisto.md](pohovor-nanecisto.md)): strukturovaný
  pohovor patří k nejlepším ukazatelům budoucího výkonu (Sackett a kol. 2022).

**Hotovo, když** (případ mimo důkaz levelu): pole od Problému po Level jsou vyplněná, dopad je změřený (nebo výslovně
„neměřeno“ s plánem), oba oponenti (`sonnet`) prošli a ona případ schválila. Pak u projektu v `moje/data.js` stav
`hotovy` a záznam dne (`vystup`; když případ stojí na funkční věci, kterou dnes postavila, `stavba`).

**Hotový projekt jde ven** (jen s jejím souhlasem v tu chvíli; tempo podle SKILL.md, Co je na řadě).
**Jeden krok za sezení**, v tomhle pořadí:
1. **LinkedIn, projekt:** do oddílu Projekty a k němu dovednosti, které dokládá (oddíl B, body 1–2).
2. **LinkedIn, příspěvek** (oddíl B, bod 6); může to být jen popis projektu.
3. **Její web**, když ho má ([vlastni-web.md](vlastni-web.md)); po prvním hotovém projektu ho navrhni.
4. **Zveřejněný skill**, když projekt stojí na jejím skillu `moje-…` ([vlastni-web.md](vlastni-web.md), Zveřejněný skill).
Texty na LinkedIn (popis projektu, příspěvek) projdou oba oponenti jako ostatní LinkedIn texty. Před
zveřejněním zkontroluj případ na osobní a důvěrné údaje. Po prvním kroku v datech stav `zverejneny`; `kde`, řádek
„Kde je venku“ v případu a `moje/linkedin.md` (Co je venku) doplňuj po každém kroku.
**Když nechce zveřejnit:** zapiš do deníku „nechce zveřejnit <projekt>, zeptat se za 4 týdny“ a do té doby se neptej.
**Vylepšení zveřejněného projektu:** stav zůstane `zverejneny`; do případu řádek „Vylepšení“ a s jejím souhlasem
aktualizuj, co je venku (projekt na LinkedInu, web), jeden krok za sezení.

## B. LinkedIn → `moje/linkedin.md`
Nejdřív **stav před** (text profilu zkopírovaný z LinkedInu, s datem; viz [internet.md](internet.md)) a, pokud je vidí,
počet zobrazení profilu, ať je s čím porovnat. Soubor založ nástrojem Write:
```
# LinkedIn
## Stav před (RRRR-MM-DD)
[text profilu, jak ho zkopírovala; počet zobrazení profilu, když ho vidí]

## Koncepty
Nový koncept s datem vkládá kouč těsně nad značku.
<!-- NOVY-KONCEPT -->

## Co je venku
Co vložila na LinkedIn a od kdy; nový řádek vkládá kouč těsně nad značku.
<!-- NOVE-VENKU -->
```

Pořadí práce, jeden bod za sezení. LinkedIn může být česky a popisky se mohou lišit; ať ti řekne, co vidí.
1. **Dovednosti (Skills).** 5–10 konkrétních, s doklady. AI dovednosti jen ty, za kterými je případ v portfoliu nebo
   prokázaný level: například práce s Claude Code, zadávání úkolů AI a kontrola výstupu, automatizace v tabulkách,
   analýza dat s AI. K nim dovednosti z oboru (ze zmapování). Žádné obecné „AI nadšenkyně“.
   - Přidání: na profilu Add profile section → Core → Add skills; jde přidat až 100 dovedností (LinkedIn Help
     „Add and remove skills on your profile“, ověřeno 13. 12. 2026).
   - Dovednosti přidej i ke každé zkušenosti: objeví se pak i v oddílu Skills (LinkedIn Help „Manage your profile
     Experience section“, ověřeno 13. 12. 2026).
2. **Projekty.** Každý případ z portfolia jako projekt a k němu dovednosti, které dokládá. Formulář projektu se může
   lišit; ať ti řekne, co na obrazovce vidí.
3. **Nadpis a souhrn (Headline, About).** Nadpis: cílová role + co dělá s AI. Souhrn: 3 krátké odstavce: co zná
   z oboru (procesy), co dělá s AI (konkrétně), čím to dokládá (1–2 výsledky s čísly, odkaz na portfolio).
4. **Zkušenosti.** U každé práce 2–4 řádky s výsledky ze zmapování (část 04). Čísla jen ta, za kterými stojí;
   důvěrná čísla bývalého zaměstnavatele nahraď poměrem nebo popisem.
5. **Featured (1–3 případy)**, až když jsou hotové body 1–2. Na profilu Add profile section → Recommended →
   Add featured; přidat jde příspěvek, článek, odkaz nebo dokument (LinkedIn Help 111587, ověřeno 13. 12. 2026).
6. **Příspěvky (psát, co dělala).** Ke každému hotovému případu krátký příspěvek: problém → co udělala s AI → jak
   ověřila → číslo → co se naučila. Bez nadsázky. Zveřejnění je veřejný obsah: jen s jejím souhlasem v tu chvíli.

**Jak to probíhá:** ona napíše zadání (pro koho text je, co má ukázat, podle čeho pozná dobrý text; podklady:
zmapování, portfolio, 3 uložené inzeráty cílové role) → AI napíše koncept (do „Koncepty“) → ona ho přepíše do svých
slov → oba oponenti (`sonnet`) → ona text vloží na LinkedIn sama.
Do „Co je venku“ zapiš, co je venku a od kdy. Po 4–6 týdnech (pravidlo programu) porovnej se stavem před (zobrazení,
oslovení od náborářů) a zopakuj [internet.md](internet.md).

## C. CV → `moje/cv/`
- `moje/cv/zaklad.md`: hlavní životopis. Klasická struktura (pozice, roky, firmy, výsledky), na konci krátký oddíl
  „Práce s AI“ s 2–3 případy a odkazem na portfolio. Kontaktní údaje si doplní ona až do verze, kterou posílá.
  Založ nástrojem Write; oddíly pak upravuj na místě:
```
# Životopis (základ)
Oddíly upravuje kouč na místě; nový oddíl vkládá těsně nad značku.

## Nadpis (cílová role)
## Praxe (pozice, roky, firma, 2–4 výsledky s čísly)
## Vzdělání a kurzy
## Dovednosti
## Práce s AI (2–3 případy, odkaz na portfolio)
<!-- NOVY-ODDIL -->
```
- `moje/cv/RRRR-MM-DD-<firma>.md`: verze na konkrétní inzerát (nový soubor, Write). Laťka (pravidlo programu): ke
  3 hlavním požadavkům z inzerátu 3 doklady ze zmapování nebo portfolia; se 2 doklady pošle a zapíše, co chybělo
  (úkol do portfolia); s méně ne. Průvodní dopis nejvýš na půl strany, stejné doklady.
- Zadání na CV a dopis píše ona (co má z inzerátu splnit, které doklady použít, podle čeho pozná hotovo); AI napíše
  koncept, ona ho upraví.
- AI dovednosti piš jako konkrétní práci, ne nálepku: důkazy o jejich účinku v životopise jsou smíšené (v jednom pokusu
  v Británii celkově bez účinku, Danilov a kol. 2024, pracovní verze; v jiném vyšší šance na pozvání, nejvíc
  u kancelářských asistentů, Stephany a kol. 2026).
- **K odeslání:** z hotového .md slož jednoduchou stránku `moje/cv/<stejný název>.html` (Write, jeden sloupec, běžné písmo), otevři ji
  v prohlížeči a ona ji uloží jako PDF (Ctrl + P, Mac Cmd + P → Save as PDF), název `Prijmeni-CV-firma.pdf`. Před odesláním zkontroluje
  kontakt, diakritiku a zalomení. Totéž průvodní dopis a návrh pro firmu.
- Oponenti oba na `sonnet` ; inzerát jim předáš jako cestu k souboru v
  `moje/trh/inzeraty/`. Odešle ona; pak zápis podle [plan-hledani.md](plan-hledani.md) (Přihlášky).

## Oponenti a data
| Výstup | Oponenti (CLAUDE.md, Dva oponenti) | `moje/data.js` |
|---|---|---|
| Případ z důkazu levelu, úprava pro roli | ne (prošel ve skillu `ai-cesta`) | záznam dne, když ho dnes upravila |
| Případ mimo důkaz levelu | oba, `sonnet` | záznam dne; po schválení projekt `hotovy` |
| Projekt venku: texty na LinkedIn | oba, `sonnet` (případ už prošel, kontroluje se text) | záznam dne (`vystup`); projekt `zverejneny`, `kde` |
| Projekt venku: web, skill | ne (případ už prošel; osobní údaje kontroluješ ty a ona) | záznam dne; `kde` |
| LinkedIn texty | oba, `sonnet` | záznam dne (`vystup`) |
| CV a dopis na inzerát | oba, `sonnet` | záznam dne; po odeslání zvyš `kariera.prihlasky` |
| Vlastní web ([vlastni-web.md](vlastni-web.md)) | ne (případy už prošly; osobní a důvěrné údaje kontroluješ ty) | záznam dne (`stavba`, když ho postavila a funguje) |
