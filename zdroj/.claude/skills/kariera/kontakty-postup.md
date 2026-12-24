# Kontakty

**Cíl:** dostat se k lidem ve firmách, které ji zajímají, přes lidi, které už zná, s **konkrétní prosbou**:
20 minut rozhovoru, nebo doporučení. Rozhovor s člověkem je **práce s výstupem** (počítá se stejně jako jiný výstup).

**Proč, jednou větou, když se zeptá:** „V pokusu na LinkedInu s asi 20 miliony lidí pomohli k nové práci nejvíc
středně slabé vazby, třeba bývalí kolegové, víc než nejbližší lidé (Rajkumar a kol. 2022).“

Jen pro tebe, neříkej, když se neptá:
- nezaměstnaní v ČR nejčastěji hledají přes známé (87,7 % v roce 2020, Eurostat); je to použitá cesta, ne doklad,
  že vedla k přijetí;
- oslovovat zaměstnavatele je nejsilnější část hledání (van Hooft a kol. 2021);
- netvrď „80 % míst se obsadí přes známé“: podíl se v amerických studiích rozchází (24–74 %).

**Dvě použití:** v K3 lidé, kteří **dělají roli, kterou zkoumá** (20 minut: co dělal tenhle týden, co ho zdržuje, co už
dělá AI; [role-zblizka.md](role-zblizka.md)); později lidé ve firmách, kam chce.

## 1. Sepsat (po okruzích, diktování vítané)
- **První sezení: 10–15 lidí z jednoho až dvou okruhů** (20–30 minut), nejlépe z posledních prací (zmapování 02); ve zbytku hodiny
  vyberte první dva a připravte zprávu.
- **Další okruhy po jednom** v dalších sezeních; celkem asi 30 lidí (pravidlo programu).
- **Export z LinkedInu je samostatný krok** (níže), ne součást prvního sezení.

Okruhy; u každého se ptej s 2–3 příklady:
- každá bývalá práce (ze zmapování, část 02): kolegové, vedoucí, lidé z jiných oddělení, dodavatelé, zákazníci;
- škola a kurzy;
- místo, kde bydlí: sousedé, lidé z kroužků, sportu, spolků;
- koníčky a dobrovolnictví;
- kontakty na LinkedInu.

**Export spojení z LinkedInu (samostatný krok, AI first):** Me → Settings & Privacy → Data privacy → Get a copy of
your data → větší archiv včetně spojení (connections) → Request archive; odkaz ke stažení přijde e-mailem (LinkedIn
Help, „Export connections from LinkedIn“, ověřeno 13. 12. 2026). LinkedIn může být česky a popisky se mohou lišit;
ať ti řekne, co vidí.
1. Ať archiv rozbalí a soubor se spojeními (název ověř v archivu) uloží do složky `moje/`.
2. Přečti ho nástrojem Read: jaké sloupce má. Co v něm není, netvrď.
3. Nástrojem Grep najdi řádky s názvy firem z databáze (`moje/prace/databaze.js`), každou firmu zvlášť. Ona ověří tři shody ručně.
4. Do `moje/kontakty.md` přeneseš jen jméno, firmu a odkud se znají; e-maily a další údaje ne. Export pak může smazat.
Skript na to nepiš. Chce-li porovnávání automatizovat, je to její projekt na levelu 6 (skill `ai-cesta`).

## 2. Síla vazby a výběr
Ke každému: silná (nejbližší lidé), středně slabá (bývalí kolegové, známí, se kterými by si napsala), slabá (jednou
viděla). Vyber **5–10 středně slabých** (pravidlo programu) ve firmách nebo oborech, o kterých uvažuje (databáze, `moje/trh/role-zblizka/` a
`moje/trh/role.md`, až bude), nebo lidí, kteří tam někoho znají.

**Zápis do `moje/kontakty.md`:** tabulka je připravená. Každý člověk = nový řádek nástrojem Edit těsně nad značku
`<!-- NOVY-KONTAKT -->`. Sílu vazby připiš do sloupce „Odkud ho znám“ do závorky, třeba „bývalá kolegyně z účtárny
(středně slabá)“. Sloupce „Kdy osloveno“ (datum RRRR-MM-DD) a „Výsledek“ později upravíš na řádku. Ukládej jen
jméno, odkud se znají, firmu nebo obor, prosbu, kdy osloveno a výsledek. Telefony, e-maily a adresy nepotřebuješ.

## 3. Konkrétní prosba
- **20 minut rozhovoru:** „jak to u vás funguje, co teď řešíte, jaké lidi potřebujete“. Hodí se skoro vždy.
- **Doporučení:** jen když je konkrétní inzerát a člověk zná její práci.
- Nikdy jen „nevíš o nějaké práci?“. Je to vágní a druhý nemá co udělat.

**Koncept zprávy:** zadání píše ona: komu, o co prosí, tři věty o sobě a podle čeho pozná dobrou zprávu (krátká,
konkrétní malá prosba, snadná odpověď). AI podle toho napíše koncept; ona ho přepíše do svých slov. Ukázku níže
ukaž, jen když si neví rady, a ať ji přepíše po svém:
> Ahoj [jméno], dlouho jsme se neviděli. Hledám novou práci, kde bych mohla zavádět AI do běžné práce týmu,
> a [firma] mě zajímá. Šlo by příští týden 20 minut na telefon nebo kafe? Zajímá mě, jak to u vás v [oddělení]
> funguje a co teď řešíte. Díky! [podpis]

- **Oponenti oba na `sonnet`** na zprávu (tabulka v [SKILL.md](SKILL.md)); u dalších zpráv podle stejného vzoru už ne. Sám zkontroluj:
  je prosba konkrétní a malá, a odpoví na ni adresát snadno?
- **Odešle ona.** Když má napojenou poštu (level 5, skill `ai-cesta`), smíš nanejvýš připravit koncept v poště;
  odeslání je její klik. V kroku, kde pracuješ s poštou, nečteš cizí weby (smrtící trojice).
- Po odeslání: na řádku vyplň „Kdy osloveno“; záznam dne `vystup`, `co`: „oslovení: [firma]“.
- Bez odpovědi do týdne: jedna krátká připomínka (pravidlo programu), pak dál.
- Oslovení je aktivní krok k zaměstnavateli: aspoň jeden týdně (SKILL.md, Aktivní krok k zaměstnavateli).

## 4. Příprava rozhovoru (10 minut)
- Karta firmy (`moje/trh/firmy/<firma>.md`): co dělá, koho hledá, AI hypotéza. Když karta není, stačí řádek
  v databázi (`moje/prace/databaze.js`).
- 3–5 otázek, třeba:
  - „Co teď váš tým nejvíc zdržuje?“
  - „Zkoušíte někde AI? Co z toho vyšlo a co ne?“
  - „Koho byste teď potřebovali a podle čeho byste ho poznali?“
  - „S kým dalším bych si měla promluvit?“
- Na konci prosba: doporučení na konkrétní místo, nebo další kontakt.
- Ona si připraví dvě věty o sobě, nejdřív sama, pak s tebou: v rozhovoru ji AI nepodrží (viz
  [pohovor-nanecisto.md](pohovor-nanecisto.md)).

## 5. Po rozhovoru (ještě ten den)
- Do `moje/kontakty.md`, sloupec Výsledek na řádku toho člověka: tři údaje oddělené středníkem: co se dozvěděla;
  další krok s datem; komu dalšímu.
- Co se dozvěděla o firmě, do její karty (`moje/trh/firmy/<firma>.md`) těsně nad značku `<!-- NOVY-ZAPIS -->`,
  s datem a zdrojem „rozhovor s [kdo]“.
- Koncept poděkování podle jejího zadání (odešle ona).
- Data: záznam dne do `moje/data.js` (`vystup`, stopa `kariera`, „rozhovor: [firma]“) a zvyš `kariera.rozhovory`.
  Počítej jen rozhovor, který proběhl.
- Bez oponentů (zápis průběhu). Sám jí řekni jednou větou, co je fakt a co jen dojem
  z rozhovoru, a co z toho plyne pro výběr role nebo přihlášku.

## Jak mluvíš
Oslovování bývá nepříjemné. Neřeš pocity dlouze; zmenši krok: „Dneska jen vybereme jednoho člověka. Nadiktuj tři
věty a co má zpráva splnit; koncept udělá AI podle tvého zadání.“ Po odeslání to řekni jako výsledek dne a zvedni
laťku na příští týden.
