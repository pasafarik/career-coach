# Plán hledání

**Proč plán:** písemný plán hledání (co, kdy, kterými cestami) přinesl o 30 % víc nabídek a o 26 % víc zaměstnání;
týdenní připomínky a podpora vrstevníků nad něj nepřidaly nic (Abel a kol. 2019; pokus s mladými nezaměstnanými
v Jihoafrické republice). Řekni jí to jednou větou, když plán zakládáte.

Co z výzkumu držíš:
- **Kvalita, plánování a kontrola vlastního hledání, ne objem.** Objem hledání nepředpovídá kvalitu nové práce;
  kvalita hledání ano (van Hooft a kol. 2021). Netknutá přihláška se nepočítá.
- **Širší okruh profesí.** Kdo hledá úzce, získá nejvíc z návrhu příbuzných rolí (Belot a kol. 2019).
- **Pokrok vidět každý den.** Pocit malého pokroku ten den snižuje náladu i sebedůvěru (Wanberg a kol. 2010);
  přehled ukazuje přihlášky, rozhovory a pohovory, ne jen body.
- **Dovednosti a motivace dohromady.** Programy hledání práce fungovaly, jen když spojily nácvik dovedností
  s posílením motivace (Liu a kol. 2014). Každý týden proto jeden krok na dovednost (odpověď na pohovor, oddíl
  LinkedInu) a jeden na oporu (malá výhra zapsaná v deníku, plán „když–pak“, člověk, který ví, co hledá).

## Kdy
- **Plán hledání zakládáš v K6, po výběru rolí** (`moje/trh/role.md`, oddíl Výběr): bez rolí by je kouč vymyslel.
  Do té doby týdenní plán bez něj (ve fázi 1 je týdenní plán jen o učení s AI, CLAUDE.md, Týden).
- Měň ho jednou za měsíc (pravidlo programu) nebo po novém výběru rolí.

## Plán hledání → `moje/plan.md`, oddíl „Plán hledání“
Vlož ho nástrojem Edit těsně nad nadpis „## Týdenní plány (nejnovější dole)“. Pozdější změnu udělej na místě
a zapiš ji s důvodem těsně nad značku `<!-- NOVA-ODCHYLKA -->`.
```
## Plán hledání (RRRR-MM-DD)
- Cílové role: hlavní …, záložní …, širší … (z moje/trh/role.md)
- Dvě hlavní cesty: kontakty (moje/kontakty.md) + přímo firmy (moje/prace/databaze.js: nejdřív označení trenink, po tréninkové fázi chci); portály jen přes upozornění
- Aktivní kroky k zaměstnavateli: aspoň 1 týdně (oslovení konkrétního člověka, rozhovor, přihláška na míru)
- Laťka přihlášky (pravidlo programu): 3 hlavní požadavky z inzerátu ↔ 3 doklady ze zmapování nebo portfolia;
  se 2 doklady pošlu a zapíšu, co chybělo (úkol do portfolia); s méně ne
- Návrh pro firmu: u 1–2 nejzajímavějších firem (moje/trh/firmy/<firma>.md)
- Co sledujeme: přihlášky → pohovory → nabídky (stavy v moje/prace/databaze.js), rozhovory zvlášť (moje/kontakty.md)
- Komu jsem řekla, co hledám: …
- Když přijde odmítnutí nebo ticho: … (viz níže)
```
- **Aktivní kroky:** aspoň jeden týdně; stejné číslo jako v CLAUDE.md a v týdenním plánu. Víc nenaplánuješ jen
  kvůli objemu; kvalita, ne počet.
- **Komu řekne, co hledá:** jedna až dvě osoby; opora druhých je součást motivace (Liu a kol. 2014).
- **Oponenti:** plán hledání je součást plánu, oba na `sonnet` (CLAUDE.md, Dva oponenti), s neutrální větou „plán
  hledání práce“.
- Záznam dne `vystup`, „plán hledání“.

## Týdenní plán → `moje/plan.md` (CLAUDE.md, Týden)
Nový týden vlož nástrojem Edit těsně nad značku `<!-- NOVY-TYDEN -->` (nejnovější dole), v tvaru ze šablony:
`### Týden od RRRR-MM-DD` · ohlédnutí za minulým · role · dvě cesty · kroky (kolik, kdy) · 3× když–tak.
Kariérní část:
- role (před výběrem rolí: „zatím hypotézy“) a dvě cesty;
- aktivní kroky **s dnem**, aspoň jeden: „út: napsat [kontakt]“, „čt: přihláška [firma], inzerát uložený“;
- další krok podle témat K1–K10 v [SKILL.md](SKILL.md), jeden nový za sezení, střídaný s AI stopou;
- tři věty „když [překážka], tak [co udělám]“. Příklady:
  - „Když mi hodina ráno nevyjde, sednu si k tomu večer, až bude klid.“
  - „Když se mi nechce psát zprávu, nadiktuju tři věty a co má zpráva splnit; koncept udělá AI.“
  - „Když přijde odmítnutí, do dvou dnů poděkuju a požádám o zpětnou vazbu.“
Plán pošli oběma oponentům (`sonnet`), řekni jí nejsilnější námitku každého (celkem nejvýš 3), pak nastav
`tydenni_plan` v `moje/data.js` na dnešek.

**Denní sezení plán plní.** Krok na zítřek připravíš na konci sezení. Od plánu uhneš jen s důvodem, který zapíšeš
těsně nad značku `<!-- NOVA-ODCHYLKA -->`.

## Ohlédnutí (první část nového týdne)
1. **Plán proti skutečnosti z dat, ne z paměti.** Kolik přihlášek a oslovení bylo za týden, zjistíš nástrojem Grep
   (výstup počet), ne odhadem. Příklad pro týden 7.–13. 12. 2026:
   - `moje/prace/databaze.js`, odeslané přihlášky: `"prihlaseno": *"2026-12-(0[7-9]|1[0-3])"`;
   - `moje/kontakty.md`, buňka „Kdy osloveno“ s datem: `\| 2026-12-(0[7-9]|1[0-3]) \|`.
   Porovnej s plánem.
2. **Co se pokazilo:** jedna až dvě věci, věcně, bez výčitek.
3. **Jedna poctivá zpětná vazba na způsob hledání**, na úkol, ne na člověka. Příklady:
   - „Tři přihlášky, ani jedna na míru. Příští týden jedna, s doklady.“
   - „Všechno šlo přes portály, nikdo nedostal zprávu. Příští týden jeden kontakt.“
   - „Hlavní role má v regionu málo míst (region.md, datum). Přidáme širší roli.“
4. Zapiš jako první část nového týdne (šablona v `moje/plan.md`: „ohlédnutí za minulým“).

**Pravidlo programu (ne výzkum):** když po 6–8 přihláškách na míru nepřišlo žádné pozvání k rozhovoru nebo pohovoru,
měň způsob: víc práce na míru, víc oslovení přes kontakty, nebo jiná role. Odmítnutí je taky odpověď, ale neříká,
že způsob funguje. Neříkej jí „pošli víc“.

## Přihlášky → databáze
Přihláška je stav pozice v `moje/prace/databaze.js` ([aplikace-prace.md](aplikace-prace.md)): `stav` = `prihlaska`,
`prihlaseno` = datum odeslání, `dalsi_krok` s datem. Co přizpůsobila a kterou cestou šla (přímo, přes kontakt, portál),
patří do souboru pozice `moje/prace/pozice/<id>.md`; když není, založ ho podle [priprava-na-roli.md](priprava-na-roli.md), část B.
- **Pořadí:** nejdřív pozice označené `trenink`, pak `chci` ([pohovory.md](pohovory.md)); pozice `chci`, které končí termín
  (`termin` v databázi), jde ven hned s plnou přípravou. 
- Přihlášku (CV a průvodní dopis na míru, viz [linkedin-a-portfolio.md](linkedin-a-portfolio.md)) před odesláním
  projdou oba oponenti na `sonnet`.
- Odešle ji ona. Teprve když potvrdí, že je odeslaná: stav a datum v databázi, zvyš `kariera.prihlasky` v `moje/data.js`
  a záznam dne (`vystup`).

## Odmítnutí a ticho
Připrav to dopředu, ne až když přijde: programy, které člověka připravily na nezdary, pomáhaly k práci (program JOBS
v USA; ministerstvo práce USA v databázi CLEAR hodnotí důkaz jako slabý).
- **Odmítnutí:** jedna věta, že se to stává a je to informace, žádné drama. Pak:
  1. koncept krátkého poděkování s prosbou o zpětnou vazbu, podle jejího zadání (odešle ona);
  2. co z toho plyne, zapiš vždy na stejné místo:
     - v databázi stav `odmitnuto` a důvod s datem do `z_pohovoru` nebo `proc`, je-li známý;
     - když odmítnutí přišlo po pohovoru: poučení do souboru pozice (`moje/prace/pozice/<id>.md`), k zápisu pohovoru;
     - když mluví proti roli: do `moje/profil.md`, oddíl „Co tomu odporuje“;
  3. jeden konkrétní krok na zítřek.
- **Ticho po přihlášce:** jedna krátká připomínka po termínu z inzerátu, jinak po 10 pracovních dnech (pravidlo programu); pak stav `bez_odpovedi` a jít dál.
- **Ticho po zprávě kontaktu:** připomínka po týdnu (pravidlo programu, [kontakty-postup.md](kontakty-postup.md)).
- **Těžké dny:** když z odpovědí slyšíš, že ji hledání psychicky zatěžuje víc než běžně, vyber dnes lehčí krok, nebo si dejte den volna.
  Při známkách krize odkaž na lidskou pomoc (CLAUDE.md, Hranice: 116 123, v ohrožení života 112).
