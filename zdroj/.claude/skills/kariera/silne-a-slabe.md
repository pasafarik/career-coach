# Profil: silné a slabé stránky

**Cíl:** poctivý profil v `moje/profil.md`: co doloženě umí, co jen tvrdí, co jí chybí pro cílové role, co má smysl
zlepšit, proč a co to přinese na trhu. Profil je podklad pro výběr rolí, LinkedIn a pohovor.

## Kdy
- **Profil v1** (K5): až jsou části zmapování 02–06 hotové a v databázi nebo v `moje/trh/inzeraty/` je aspoň 5 inzerátů
  pro role, o kterých uvažuje (pravidlo programu; bez inzerátů se mezery nedají poctivě určit). Profil v1 přichází
  před výběrem rolí: výběr vychází z jeho mezer a shrnutí.
- **Průběžně:** po zkoušce dovednosti, po novém případu v portfoliu, po pohovoru, po „proč to nevyjde“.

## Podklady (přečti je, než začneš)
`moje/zmapovani/`, `moje/internet.md`, `moje/trh/role-zblizka/`, `moje/prace/databaze.js`, `moje/trh/inzeraty/`, `moje/level.md`,
`moje/portfolio/`.

## Profil v1 ve dvou sezeních (každé asi hodina)
**1. sezení: body 1–3. 2. sezení: body 4–6.** Na konci 1. sezení zapiš, co je hotové, ať příště navážeš.
1. **Silné stránky (doložené).** Jen to, co má doklad: výsledek ze zmapování (část 04) s číslem, zkouška, dokument,
   zpětná vazba od někoho jiného, prokázaný level. Ke každé: co, doklad (odkaz na soubor), pro kterou roli se hodí.
   Zápis: oddíl „Silné stránky (doložené)“, těsně nad `<!-- NOVA-SILNA -->`.
2. **Tvrzení o sobě (s datem).** Co říká, ale doložené není: „13. 12. říká, že Excel umí dobře.“ Ke každému napiš,
   čím se dá doložit (krátká zkouška, případ, reference) a kdy to uděláte. Zápis: oddíl „Tvrzení o sobě (s datem)“, těsně nad `<!-- NOVE-TVRZENI -->`.
3. **Slabé stránky a mezery.** Porovnej s uloženými inzeráty: co žádají a co ona nemá nebo nedoloží. Formuluj je
   jako chybějící dovednost nebo doklad, ne jako vlastnost člověka („chybí doklad, že umí vést projekt“, ne „není
   vůdčí typ“). Přidej, čemu se ve zmapování vyhýbala.
4. **Co zlepšit a jestli to má smysl.** Tabulka (níže). Pravidla:
   - zlepšuj jen to, co se žádá v inzerátech cílových rolí, nebo co potřebuje k vedení zavádění AI (měřit
     před → po, vysvětlit lidem, proč je výsledek správný, popsat postup);
   - v kolika inzerátech se co žádá, zjistíš nástrojem Grep nad `moje/trh/inzeraty/` (seznam souborů se shodou),
     ne odhadem;
   - učit se krátce a cíleně, navázat na případ do portfolia, ne na otevřený kurz: pomoc s hledáním působí rychle,
     vzdělávací programy až po 2–3 letech (Card a kol. 2018);
   - placená rekvalifikace je velké rozhodnutí: oba oponenti na `sonnet` a ty dej aspoň jeden protiargument. České
     rekvalifikace nemají žádné vyhodnocení příčinného účinku (MPSV 2024).
5. **Co tomu odporuje.** Sem patří:
   - tvrzení, kterým odporuje doklad (zkouška dopadla jinak, zmapování říká něco jiného);
   - přání, kterým odporují fakta (chce jen práci z domova, ale v regionu je jí málo; s odkazem na data z `moje/trh/`);
   - výsledek „proč to nevyjde“.
   Hledej aktivně: ve zkouškách, ve zmapování, v datech z `moje/trh/`. Když nic nenajdeš, napiš „rozpor nenalezen;
   hledal jsem v: …“. Nic nevymýšlej jen proto, aby oddíl nebyl prázdný.
6. **Shrnutí pro trh** (3 věty): co nabízí (znalost oboru a procesů + práce s AI), komu (typ role a firmy), čím to
   dokládá. Z toho později vznikne nadpis a souhrn na LinkedInu.

## Zápis do `moje/profil.md`
- **Jen u profilu v1** vlož nástrojem Edit nad nadpis „## Co tomu odporuje“ dva nové oddíly (body 3 a 4). Později je
  upravuj na místě; znovu je nevkládej (značka v souboru smí být jen jednou):
```
## Slabé stránky a mezery (RRRR-MM-DD)
- …

## Co zlepšit
Nový řádek vkládá kouč těsně nad značku; verdikt upravuje na řádku.
| Mezera | V kolika z N uložených inzerátů (odkazy) | Co to přinese (role, cíl) | Kolik času nebo peněz | Jak doložím | Verdikt (teď / později / ne) a proč |
|---|---|---|---|---|---|
<!-- NOVA-MEZERA -->
```
- **Shrnutí pro trh** (bod 6) vlož jen u profilu v1 jako oddíl „## Shrnutí pro trh“ pod oddíl Cíl (nad nadpis
  „## Zkušenosti“); později ho upravuj na místě.
- Ostatní oddíly profilu už existují; doplňuj je, nepřepisuj.

## Jak mluvíš
- Řekni jednou větou, co v profilu drží, a nejvýš 3 hlavní mezery s tím, co s nimi.
- Když nesouhlasí se slabou stránkou: „Co by mě přesvědčilo: [doklad]. Když ho máš, přepíšu to.“ Bez nového dokladu
  stanovisko neměň.
- Žádné hodnocení osoby, jen dovedností a dokladů.

## „Proč to nevyjde“ (jednou za 3 týdny, CLAUDE.md, Týden)
Když je `proc_to_nevyjde` v datech starší než 21 dní: pusť agenta `oponent` (model `sonnet`) s cestou k
`moje/profil.md` (oddíl Cíl), `moje/plan.md` a `moje/trh/role.md` (až je) a neutrální větou „Hlavní cíl a plán
hledání: proč nemusí vyjít.“ Výsledek zapiš do oddílu „Co tomu odporuje“ s datem a nastav `proc_to_nevyjde`
v `moje/data.js` na dnešek. Z nejsilnějšího důvodu udělej úkol do příštího týdenního plánu.

## Oponenti a data
- **Profil v1: oba oponenti na `sonnet`** (tabulka v [SKILL.md](SKILL.md)); drobné úpravy profilu bez nich.
- Záznam dne do `moje/data.js`: `vystup`, stopa `kariera`, „profil v1, 1. část“ nebo „profil v1, 2. část“.
