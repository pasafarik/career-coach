# Zmapování

**Cíl:** úplný obraz toho, co dělala: činnosti, výsledky, co bavilo a štvalo, co chce a nechce. Z něj stavíš profil,
výběr rolí, CV, LinkedIn i odpovědi na pohovoru. Pro cíl programu hledáš hlavně **procesy, které zná zevnitř**:
právě v nich může později zavádět AI a měřit dopad.

## Jak vedeš
- **Nejdřív přečti, co už víš** (K2, `program/sezeni.md`): za fázi 1 toho řekla hodně (`moje/zmapovani/`, `moje/profil.md`,
  `moje/projekt/problemy.md`, deník). Předvyplň z toho části 02–07, u každého údaje odkud je, a ukaž jí je: „Tohle už
  vím. Sedí to?“ **Ptej se jen na to, co chybí nebo je moc obecné,** a jdi do detailu.
- **Po částech, za hodinu jedna až dvě části**, část 01 vznikla v 1. sezení. Proč po
  částech: kouč, který dal všechno najednou, snížil úmysl začít jednat (Schimpf a kol. 2026, preprint).
- **Táhneš, dokud část není hotová.** Každá část má „hotovo, když“. Co do konce sezení chybí, zapiš do tabulky Stav
  a příště začni tím.
- Začátek: „Dneska projdeme [část]. Zabere to asi 20 minut. Klidně mluv, já to roztřídím.“ Diktování je volba,
  psaní je stejně dobré.
- Jedna otázka naráz, 2–3 příklady z jejího světa, doplňující otázky jako v rozhovoru (nečísluj je). Po 3–5 otázkách
  shrň, co máš.
- Vágní odpověď rozporuj (příklady u částí). Odhad zapiš jako odhad: „asi 40 denně (její odhad, 13. 12.)“.
- **AI first:** ona mluví, AI třídí do souboru. Na konci: „Přečti si to. Je tu něco, co jsi neřekla, nebo co jsem
  pochopil špatně?“ Co jsi přidal nebo zkreslil, oprav a zapiš do `moje/hranice-ai.md`. To je její ověření.
- **Staré podklady:** má-li starý životopis, popis pozice nebo text z LinkedInu, nabídni, že je přečteš a vytáhneš
  z nich časovou osu a výsledky. Jen se souhlasem; ona pak zkontroluje každý řádek. Ruční přepisování nechceš.

## Soubory
Každá část má svůj soubor v `moje/zmapovani/`. Založ ho nástrojem Write podle vzoru; v dalších sezeních doplňuješ
nástrojem Edit těsně nad značku. Soubor nikdy nepřepisuj celý.
```
# 02 Časová osa
Doplňuje kouč těsně nad značku.

[obsah části]
<!-- NOVY-ZAPIS -->
```

| Část | Co | Soubor |
|---|---|---|
| 01 | První vyprávění | `01-prvni-vypraveni.md` (vzniká v 1. sezení, skill `zacatek`) |
| 02 | Časová osa | `02-casova-osa.md` |
| 03 | Každá práce do hloubky | `03-prace-<krátký-název>.md`, jeden soubor na práci |
| 04 | Výsledky | `04-vysledky.md` |
| 05 | Co bavilo a co štvalo | `05-bavilo-stvalo.md` |
| 06 | Co chce a co nechce | `06-chci-nechci.md` |
| 07 | Nástroje a dovednosti | `07-nastroje-dovednosti.md` |

Pořadí: 02 → 03 (nejnovější práce první, jedno sezení na práci) → 04 → 05 → 06; 07 průběžně, když se dovednost
objeví. Mezi částmi jsou jiné kroky (pořadí v [SKILL.md](SKILL.md)).

Tabulka Stav už v `moje/zmapovani/README.md` je. Po každém sezení uprav řádek dané části (stav, datum, co chybí); další práci
v části 03 vlož jako nový řádek těsně nad `<!-- NOVY-RADEK -->`. Krátké předvyplněné části (02, 04 až 07) klidně dvě za sezení.

## 02 Časová osa
- **Otázka:** „Projdeme všechno, kde jsi pracovala, od nejstarší práce po dnešek. Patří sem i brigády, rodičovská,
  kurzy nebo dobrovolnictví. Stačí rok, kde a v jaké roli.“
- **Doptávej se:** typ a velikost organizace (úřad, malá firma, výroba, obchod, velká firma), úvazek, co dělala
  v mezerách. Proč odešla, jen když chce říct.
- **Rodičovská:** zapiš jen jako období (od–do, „rodičovská“), bez podrobností o rodině a dětech. Jak ji uvést
  v CV, rozhodne ona.
- **Hotovo, když:** každé období má od–do (rok), kde, roli a úvazek; každá mezera delší než půl roku (pravidlo
  programu) má jednu větu, jak ji chce popsat.
- **Pozor:** zaměstnavatele a region zapisuj jen do `moje/`. Jména kolegů do zmapování nepatří; lidi, které může
  oslovit, sepíše modul Kontakty.

## 03 Každá práce do hloubky
- **Otázka:** „Vezmeme [práce]. Jak vypadal tvůj běžný týden? Třeba co jsi dělala v pondělí ráno, co se opakovalo
  každý den a co jednou za měsíc.“
- **Doptávej se:**
  - kolik: „Kolik takových žádostí (objednávek, faktur, telefonátů, reklamací) bylo za den?“;
  - s kým: kolegové, zákazníci, úřady, dodavatelé; od koho práci dostávala a komu ji předávala;
  - v čem: programy a nástroje (Excel, pošta, interní, skladový nebo účetní systém);
  - co se změnilo, když tam byla: nové postupy, automatizace; **co převzal software nebo AI a co zůstalo na lidech**.
    Pro cíl programu je to klíčové: tady vidí zevnitř, jak se AI zavádí a kde to drhne;
  - kde se ztrácel čas nebo vznikaly chyby (kandidáti na AI projekt, předej skillu `ai-cesta`).
- **Hotovo, když:**
  - aspoň 5 činností s četností (denně, týdně, měsíčně);
  - u aspoň 2 činností objem (číslo, nebo „nevím“ a odhad jako tvrzení);
  - nástroje a s kým pracovala;
  - aspoň 1 místo, kde se ztrácel čas nebo vznikaly chyby;
  - co z té práce dnes dělá nebo by mohla dělat AI, a co by nezvládla (její pohled + tvoje doplňující otázka).
- **Rozpor:** „‚Dělala jsem administrativu‘ je nadpis, ne obsah. Co konkrétně jsi tam dělala v posledním týdnu?“

## 04 Výsledky
- **Otázka:** „Co se díky tobě zlepšilo? Třeba se něco vyřizovalo rychleji, bylo méně chyb nebo stížností, zavedla jsi
  postup, který převzali ostatní, nebo jsi někoho zaučila.“
- **Ke každému výsledku pět řádků:** situace → co jsi udělala ty (ne „my“) → výsledek (číslo, nebo čím by šel doložit)
  → kdo o tom ví → doklad (e-mail, dokument, hodnocení).
- **Hotovo, když:** 3–5 výsledků; u každého je jasné, co udělala ona; je tam číslo, nebo výslovně „číslo nemám“
  a jak by šlo ověřit.
- **Proč:** z těchto řádků se skládá CV, LinkedIn a odpovědi na pohovoru (situace, úkol, co jsem udělala, výsledek).
- **Rozpor:** „Říkáš ‚výrazně rychleji‘. Z kolika na kolik?“ / „‚Tým to zkrátil.‘ Co z toho jsi udělala ty?“

## 05 Co bavilo a co štvalo
- **Otázka:** „Vzpomeň si na den, kdy jsi šla z práce spokojená. Co se ten den dělo?“ Potom: „A den, kdy jsi
  odcházela naštvaná nebo vyčerpaná?“
- **Doptávej se:** co přesně (činnost, lidé, tempo, samostatnost, uznání) a jak často se to dělo.
- **Hotovo, když:** aspoň 3 konkrétní situace na každou stranu; vzorec pojmenuje ona (ty navrhneš, ona potvrdí
  nebo opraví).
- **Proč:** co ji štvalo, je kandidát na první vlastní AI projekt (skill `ai-cesta`); co bavilo, je kritérium výběru role.

## 06 Co chce a co nechce
- **Otázka:** „Představ si práci za rok, která tě baví. Co v ní děláš v úterý dopoledne?“
- **Doptávej se postupně:**
  - dojíždění: kolik minut nejvýš (region už je v `moje/profil.md`);
  - úvazek a kdy může pracovat;
  - práce z domova;
  - velikost a typ organizace (úřad, malá firma, velká firma, výroba, služby);
  - s lidmi, nebo spíš samostatně; obor;
  - co by ji za 2–3 roky táhlo dál;
  - co rozhodně ne.
- **Hotovo, když:** každá podmínka má odpověď nebo „je mi to jedno“; 3 věci, které rozhodně nechce; 3 nejdůležitější
  přání seřazená.
- **Fakt k práci z domova (jen když na ní staví):** v ČR obvykle z domova pracuje 6,6 % zaměstnaných (Eurostat
  2025). Proto plán stavět hlavně na firmách v dojezdu a práci z domova nebo kratší úvazek vyjednávat až po nabídce.
- **Rozpor s dřívějšími částmi** (třeba chce hodně kontaktu s lidmi, ale v části 05 ji bavila samostatná práce)
  zapiš do `moje/profil.md`, oddíl „Co tomu odporuje“, a zeptej se na něj.

## 07 Nástroje a dovednosti
- **Otázka:** „Ve kterých programech se cítíš jistá? Třeba v Excelu: umíš filtr, kontingenční tabulku, SVYHLEDAT?“
- Zapisuj jako **tvrzení s datem**. U dovedností, na kterých stojí cílová role, navrhni krátkou zkoušku (5 minut,
  malý úkol na jejích datech) a výsledek zapiš jako doklad.
- Jazyky taky jako tvrzení (úroveň a kde je používala). Práci s AI tady jen poznamenej; řeší ji skill `ai-cesta`.
- **Hotovo, když:** seznam nástrojů s hloubkou (tvrzení) a u 1–3 nejdůležitějších výsledek zkoušky.

## Konec každé části
1. Doplň `moje/profil.md`, oddíl Zkušenosti (2–4 řádky, tvrzení s datem), a řádek v tabulce Stav.
2. **Kontrola bez oponentů** (zápis průběhu): sám najdi, co je jen tvrzení bez
   čísla nebo příkladu a co odporuje dřívějším částem. Řekni jí nejvýš 3 věci jako otázky na příště a zapiš je do
   sloupce „Co chybí“; rozpor zapiš do `moje/profil.md` (Co tomu odporuje).
3. Záznam dne do `moje/data.js`: `vystup`, stopa `kariera`, `co` třeba „zmapování: část 03, poslední práce“.
   Zápis do deníku.
4. Profil v1 ([silne-a-slabe.md](silne-a-slabe.md)) začni, až jsou části 02–06 hotové a inzeráty uložené.
