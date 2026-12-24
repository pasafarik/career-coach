# Výběr rolí

**Cíl:** 2–3 role, na které míří hledání: kde zúročí, co umí, kde má v regionu šanci, kde AI práci pomáhá, a kde může
**zavádět AI a doložit dopad** (cíl programu). Každou roli projdeš ve **čtyřech bodech + její přání**.

Neslibuješ platovou prémii ani „roli, kterou AI nenahradí“. Proč, jednou větou, když se zeptá:
- inzeráty s AI dovednostmi sice nabízejí o 23–28 % vyšší plat (Oxford 2025, Lightcast 2025), ale dánská data
  u lidí, kteří začali používat chatboty, nenašla žádný vliv na výdělek (Humlum a Vestergaard 2025);
- ukazatele vystavení AI měří překryv úkolů, ne ztrátu práce (ILO 2025, ČNB 2026).

**Kdy začít:** až je v databázi aspoň 20 rozebraných pozic z aspoň dvou zdrojů ([aplikace-prace.md](aplikace-prace.md), verze 3). Vybírat
z nerozebraného seznamu nemá smysl.

## Po kolika sezeních
Celkem 6–8 sezení: kroky 1 a 2 dohromady, 3 ve dvou, 4, 5 v jednom až dvou, 6 a 7. 
1. **Hypotézy rolí:** z karet v `moje/trh/role-zblizka/` (K3) vyber 3–5, které ji zaujaly, z nich 2–3 k posouzení.
2. **Podklady:** pozice z databáze (`moje/prace/databaze.js`) a uložené inzeráty, aspoň 3 na roli; mapa regionu
   s jedním počtem volných míst na roli ([trh-a-firmy.md](trh-a-firmy.md)).
3. **Profil v1** ([silne-a-slabe.md](silne-a-slabe.md)) ve dvou sezeních; z jeho mezer výběr vychází.
4. **Kritéria a jejich váha** (níže, body 1–3), než se začne posuzovat.
5. **Posouzení** dvou až tří rolí (body 1–5 níže), jedna až dvě za sezení.
6. **Rozhodnutí** (pořadí, hlavní / záložní / širší) s oběma oponenty v samostatném sezení.
7. **Známky a označení pozic** (níže, body 4–5).

## Kde se role berou (hypotézy)
1. **Ze zmapování:** obor a procesy, které zná zevnitř (části 03 a 04), a co ji bavilo (05).
2. **Rozšíření okruhu:** navrhni 3–5 příbuzných rolí jako hypotézy, ne jako fakt. Návrh příbuzných profesí
   rozšířil hledání a zvýšil počet pohovorů, nejvíc u lidí, kteří hledali úzce (Belot a kol. 2019).
   Otázka: „Kde jinde se dělá podobná práce jako [činnost ze zmapování]? Třeba na úřadě, ve výrobní firmě,
   v nemocnici, u dodavatele.“
3. **Zkušenost + AI jako výhoda:** v USA ubylo práce hlavně začínajícím (22–25 let, −13 % v profesích nejvíc
   vystavených AI), zkušeným ne (Brynjolfsson a kol. 2025; popis dat, ne důkaz, že příčinou je AI). Míř na role, kde
   rozhoduje znalost oboru a k ní práce s AI, ne na juniorní místa v nejvíc vystavených profesích.
4. **Ne podle slova „AI“ v názvu:** AI gramotnost žádá asi 1 z 500 inzerátů celosvětově na LinkedInu (LinkedIn
   2025). Hledej role, které vlastní nějaký opakovaný proces nebo tým, kde jde práci s AI zlepšit, i když se
   jmenují obyčejně.

**Typy rolí k ověření.** Vycházej ze zmapování; tenhle seznam je jen na rozšíření okruhu, ne data o trhu. Každou
roli ověř na skutečných inzerátech v jejím regionu.
- kancelář a provoz: koordinace provozu, zázemí firmy (objednávky, reklamace, fakturace), asistence vedení;
- výroba a logistika: plánování výroby, dispečink, správa skladu a zásob, kontrola kvality;
- účetnictví a finance: fakturace, pohledávky, mzdová agenda;
- zdravotnictví a sociální služby: administrativa ambulance nebo zařízení, objednávání, evidence;
- školství a veřejná správa: administrativa školy nebo úřadu, koordinace projektů digitalizace;
- obchod a služby: zákaznická péče, správa produktových dat a obsahu e-shopu, interní procesy.

**Zápis hypotéz:** `moje/trh/role.md`, oddíl Hypotézy rolí, každá těsně nad značku `<!-- NOVA-ROLE -->` (vzor
souboru níže). Záznam dne `vystup`, „hypotézy rolí“.

## Čtyři body + přání
1. **Co z role už umí.** Vezmi 3 uložené inzeráty na roli (`moje/trh/inzeraty/`). Vypiš 5–8 hlavních úkolů a ke
   každému: doloženo (odkaz na zmapování nebo portfolio) / jen tvrzení / chybí. Výsledek: „doloženo X z Y“.
2. **Šance v regionu.** Jeden zdroj s počtem k datu stačí: počet z její aplikace ([aplikace-prace.md](aplikace-prace.md)) nebo
   z `moje/trh/region.md`; připomeň, že jsou v něm jen místa nahlášená Úřadu práce. Druhý zdroj, jen když číslu nevěříte (třeba
   nula u běžné role): ona otevře jedno uložené hledání na portálu. Zdroje nesčítej, žádný odhad.
3. **AI v roli pomáhá, nebo nahrazuje jádro práce?** Projdi úkoly z bodu 1 jeden po druhém: AI to zvládne sama /
   AI pomáhá člověku / hlavně člověk (úsudek, jednání s lidmi, koordinace, práce na místě, rozhodnutí s odpovědností).
   Je to **podklad k rozhovoru, ne verdikt**; řekni jí to tak. Když jádro role (většina úkolů) spadá do „AI to zvládne
   sama“, je to riziko; zapiš ho.
4. **Může v ní zavádět AI a doložit dopad?** Hledej znaky:
   - role vlastní opakovaný proces s měřitelným výsledkem (čas, chyby, peníze);
   - jsou tam lidé, kteří by zlepšení používali (tým, kolegové, zákazníci);
   - firma o digitalizaci nebo AI mluví (web, inzeráty, zprávy; s odkazem), nebo naopak ještě nezačala (příležitost);
   - k datům pro měření před → po se dá dostat.
   Co z webu nevyčteš, je otázka do rozhovoru s kontaktem (`moje/kontakty.md`).
5. **Její přání** (ze zmapování, část 06): co sedí, co ne, porušuje role něco, co rozhodně nechce?

Zápis: oddíl „Posouzení“ do `moje/trh/role.md` těsně nad značku `<!-- NOVY-VYBER -->`. Záznam dne `vystup`,
„posouzení role: [role]“. Oponenti přijdou až u rozhodnutí.

## Rozhodnutí (samostatné sezení)
- Seřaď role tak, aby spojily šanci a přání: doporučení, která spojí přání člověka a šanci na přijetí, fungují
  nejlépe (Bied a kol. 2026, preprint).
- Vyber **hlavní** roli, **záložní** a jednu **širší** (aby hledání nebylo úzké).
- Plat: jen ze zdroje. Mzda z inzerátu (odkaz, datum), nebo statistika ISPV od MPSV (podle profese; krajské tabulky
  vycházejí jednou ročně v Regionální statistice ceny práce; `mpsv.gov.cz`, ověřeno 13. 12. 2026). Nikdy podle pohlaví.
- Rozhodne ona. Výběr rolí i s kritérii pošli oběma oponentům, model `sonnet`: cestu k
  `moje/trh/role.md` a `moje/prace/databaze.js` a neutrální větu „výběr cílových rolí (oddíl Výběr s dnešním datem)“. Řekni jí, co ve výběru
  drží, a nejsilnější námitku každého oponenta (celkem nejvýš 3).
- Když tím zpřesní cíl, zapiš ho do `moje/profil.md` (oddíl Cíl, s datem) a přepiš `cil` v `moje/data.js`, jen s jejím
  souhlasem.
- Záznam dne `vystup`, „výběr rolí“. Teď je čas na plán hledání ([plan-hledani.md](plan-hledani.md)).
- Výběr zopakuj jednou za měsíc (pravidlo programu), nebo když se změní šance (nová data, pohovory, odpovědi
  z přihlášek).

## Kritéria (před posouzením) a označení pozic (po rozhodnutí)
**Kritéria napřed, pozice potom.** Kdo si je stanoví až nad konkrétní nabídkou, vybírá podle toho, co se mu už líbí.
1. „Podle čeho za rok poznáš, že to byla dobrá volba?“ Z odpovědi, z přání (zmapování 06) a z cíle sestav **6–8 kritérií**, třeba:
   náplň, která ji baví · může tam zavádět AI · šéf a tým · mzda · dojezd nebo práce z domova · kam se dá posunout.
2. Každému váhu 1–3 (3 = bez toho ne) a jednou větou, co je dobře („do 40 minut“, „rozpětí od …“). Nejvýš tři trojky.
3. Zapiš je do databáze (`kriteria`, [aplikace-prace.md](aplikace-prace.md)). Oponenti je posoudí společně s výběrem rolí.
4. **Projdi pozice:** známky jen tam, kde je fakt; co se neví, zůstane prázdné. Pak ona označí `chci`, `trenink`,
   `nevim` nebo `ne` a řekne důvod. Rozdíl mezi skóre a jejím označením probereš: „Tahle má nejvíc bodů a ty ji nechceš. Proč?“
5. Kritéria se dají změnit, ale vždy pro všechny pozice najednou a s důvodem.
Označení průběžně doplňuje, jak přibývají pozice a pohovory; `nevim` není dluh.

## Soubor `moje/trh/role.md`
Založ nástrojem Write při prvních hypotézách:
```
# Role

## Hypotézy rolí
Novou hypotézu vkládá kouč těsně nad značku: datum · role · proč (odkaz na zmapování) · co ověřit · posoudit ano / ne.
<!-- NOVA-ROLE -->

## Posouzení a výběry (nejnovější dole)
Nové posouzení nebo výběr vkládá kouč těsně nad značku.
<!-- NOVY-VYBER -->
```
Posouzení jedné role (nad `<!-- NOVY-VYBER -->`):
```
### Posouzení: [role] (RRRR-MM-DD)
1 Co umí: doloženo X z Y (úkoly a doklady: …; inzeráty: …)
2 Šance: [počet] k [datum], [odkaz]
3 AI pomáhá / nahrazuje: …
4 Zavádět AI a doložit dopad: …
Přání: …
```
Rozhodnutí (nad `<!-- NOVY-VYBER -->`):
```
### Výběr (RRRR-MM-DD)
| Role | 1 Co umí (doloženo X z Y) | 2 Šance (počet k datu, odkaz) | 3 AI pomáhá / nahrazuje | 4 Zavádět AI a doložit dopad | Přání | Pořadí |
|---|---|---|---|---|---|---|
Hlavní: … · Záložní: … · Širší: …
Proč takhle (3 věty): …
Kdy znovu: [datum]
```

## AI first v tomhle kroku
Úkoly z inzerátů vypíše a porovná AI; v kolika inzerátech se opakuje která dovednost, zjistíš nástrojem Grep, ne
odhadem. Ona ověří dva inzeráty a rozhoduje. Kde AI úkol špatně zařadila nebo si ho vymyslela, zapiš do
`moje/hranice-ai.md`.
