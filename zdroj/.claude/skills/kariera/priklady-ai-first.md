# Zásobník AI-first úkolů pro hledání práce

**Jen fáze 2** (v datech vyplněné `faze2_od`). Ve fázi 1 vybírá AI úkoly skill `ai-cesta` z jejího života.

Hledání práce je skutečný problém z jejího života, na kterém se AI first učí nejlépe. Tady jsou úkoly, ze kterých
vybíráš dnešní krok nebo odpověď na otázku „jak by to udělala AI?“. Nejen „postav aplikaci“: dokumenty, tabulky,
pošta, kalendář, weby, data, učení, vlastní nástroje a agenti.

Jak číst: **úkol** · co dělá AI · co dělá ona a jak ověří · level (podle skillu `ai-cesta`) · kam se zapíše.
U každého úkolu platí čtyři otázky z CLAUDE.md: jak by to udělala AI → co předám → jak jsem to ověřila → co se
pokazilo (→ `moje/hranice-ai.md`). Když úkol zároveň dokládá level, předej ho skillu `ai-cesta`; když má změřený
dopad, je to případ do portfolia.

Pravidla pro všechny: čísla a fakta s odkazem a datem; zadání pro AI píše ona; odesílá a zveřejňuje ona; weby čte
agent `ctenar` (na její soubory nevidí) a v jednom kroku se nespojí její soubory, cizí web a odeslání (smrtící
trojice); počty a vyhledávání v jejích souborech dělá nástroj Grep, ne odhad. Kód vzniká jen v její aplikaci na
hledání práce ([aplikace-prace.md](aplikace-prace.md)).

## Texty a dokumenty
1. **Zmapování diktováním.** AI roztřídí nadiktované vyprávění do části zmapování · ona přečte a najde, co AI přidala
   nebo zkreslila · L1–2 · `moje/zmapovani/`.
2. **Rozbor mezer CV × inzerát.** AI porovná CV s jedním uloženým inzerátem; každé tvrzení musí citovat CV nebo
   inzerát · ona zkontroluje citace a najde aspoň jednu chybu AI · L2 · `moje/cv/`.
3. **Tři verze nadpisu na LinkedIn podle kritérií.** Předem napíše, podle čeho pozná dobrý nadpis (role, AI, číslo,
   délka); AI dá tři verze · ona vybere podle kritérií, ne podle pocitu · L3 · `moje/linkedin.md`.
4. **Zadání na průvodní dopis.** Cíl, publikum, co je hotovo (půl strany, tři doklady, žádné číslo, které není
   v portfoliu) · ona dopis přijme nebo vrátí podle zadání · L3 · `moje/cv/`.
5. **Návrh pro firmu (1 strana).** Podle jejího zadání AI udělá koncept: proces z inzerátu nebo z rozhovoru, co v něm
   udělá AI, jak se ověří výsledek, jak se změří před → po; fakta o firmě s odkazem, zbytek jako hypotéza · ona ho
   přepíše, ručí za něj a použije v rozhovoru nebo jako přílohu přihlášky · L3 · karta firmy
   (`moje/trh/firmy/<firma>.md`).
6. **Skeptický náborář.** Agent `naborar` posoudí její CV nebo LinkedIn · ona rozhodne, kterou námitku přijme,
   a řekne proč · L2–3 (ukázka agenta) · nepřijaté námitky do `moje/profil.md` (Co tomu odporuje).
7. **Výroční zpráva firmy.** `ctenar` shrne výroční zprávu ze Sbírky listin: čím firma žije a co řeší · ona ověří dvě
   čísla přímo ve zdroji · L3 · karta firmy.
8. **Poděkování po odmítnutí s prosbou o zpětnou vazbu.** AI koncept podle jejích tří vět · ona upraví a odešle sama ·
   L2 · databáze (stav).

## Tabulky a data
9. **Kolik přihlášek došlo dál.** Grep spočítá v `moje/prace/databaze.js`, kolik pozic má který stav (`prihlaska`, `pohovor`, `nabidka`,
   `odmitnuto`, `bez_odpovedi`) · ona ověří součty · L2 · ohlédnutí v `moje/plan.md`. Graf z toho umí její aplikace.
10. **Co se v inzerátech žádá.** Grep najde, ve kterých uložených inzerátech je která dovednost (seznam souborů) ·
    ona otevře dva inzeráty a zkontroluje, že to sedí · L2 · tabulka „Co zlepšit“ v `moje/profil.md`.
11. **Volná místa Úřadu práce** (verze 1 její aplikace, [aplikace-prace.md](aplikace-prace.md)). Kód projde denní soubor
    a vybere místa v jejích okresech · ona porovná 5 pozic se zdrojem · L6 · `moje/prace/`, číslo k datu do
    `moje/trh/region.md`.
12. **Mzdy ze zdroje.** `ctenar` vytáhne z krajské tabulky ISPV řádky pro její cílové profese · ona ověří dvě čísla
    v původním dokumentu · L3 · `moje/trh/role.md`.
13. **Kontakty z LinkedInu.** Grep najde v exportu spojení lidi z firem v databázi · ona ručně ověří tři
    shody · L2 · `moje/kontakty.md`. Automatické porovnávání je projekt na level 6.
14. **Kolik času co stojí.** Tabulka „před → po“ pro jeden opakovaný úkol (stopky na 2–3 bězích) · ona měří sama,
    AI spočítá průměr a rozdíl a ona jeden výpočet ověří na kalkulačce · L3–6 · případ v `moje/portfolio/`.

## Pošta a kalendář (konektory; nejdřív kontrola smrtící trojice)
15. **Odpovědi firem z pošty.** Agent najde v poště odpovědi zaměstnavatelů za 30 dní a doplní tabulku přihlášek ·
    ona ověří 5 řádků proti schránce a zapíše, co agent minul · L5 · `moje/prace/databaze.js`.
16. **Odpověď na pozvánku k pohovoru.** AI připraví koncept v poště · odeslání je její klik · L5.
17. **Termíny do kalendáře.** Pohovory a rozhovory s kontakty do kalendáře, k nim připomínka s dalším krokem ·
    ona zkontroluje datum a čas proti pozvánce · L5.
18. **Staré dokumenty z disku.** S napojeným diskem AI najde staré popisy práce a hodnocení a vytáhne z nich výsledky
    do zmapování · ona schválí každý výsledek · L5 · `moje/zmapovani/04-vysledky.md`.

## Weby
19. **Pět firem za jedno sezení.** Agenti `ctenar` (každý na jednu firmu) podle jejího zadání přečtou weby a vrátí
    údaje s odkazy · ona otevře dva odkazy u každé firmy · L3–5 · `moje/prace/databaze.js`.
20. **Přehled před rozhovorem.** `ctenar` udělá jednostránkový přehled o firmě a týmu z veřejných zdrojů · ona označí,
    co z toho použije jako otázku · L3–5 · karta firmy.
21. **Hlídač kariérních stránek** (její projekt, skill `ai-cesta`). Kód jednou týdně stáhne kariérní stránky vybraných
    firem a ohlásí nové inzeráty; web čte jen krok, který nevidí `moje/` · ona ověří jeden ohlášený inzerát na webu ·
    L6–7 · `moje/projekt/<název>/`.
22. **Upozornění na nová místa.** Na portálu nastaví upozornění podle profese a místa (funkci ověř na portálu)
    a čte je sama · L1 (malý krok, který ušetří proklikávání). Agent nad upozorněními v poště · L5, s kontrolou
    smrtící trojice.

## Učení zdarma
23. **Audio o firmě.** Gemini Notebook (dřív NotebookLM) udělá z webu firmy, výroční zprávy a inzerátu audio přehled ·
    ona si poslechne a zapíše tři věci, které použije v rozhovoru · L2–4 · karta firmy.
24. **Kvíz před pohovorem.** Z týchž zdrojů kvíz; co neví, doplní do taháku · L2–4 · `moje/pohovor.md`.
25. **Jedna chybějící dovednost.** Z inzerátů cílové role krátký plán na jednu dovednost, navázaný na případ do
    portfolia, ne na kurz · L3 · tabulka „Co zlepšit“.

## Vlastní kouč a vlastní nástroje
26. **Vlastní pravidlo pro kouče.** Třeba „u každého inzerátu mi nejdřív řekni, jestli je v dojezdu“ · ona pravidlo
    napíše do `moje/pravidla.md` a vyzkouší, že platí · L4.
27. **Skill `moje-dopis`.** Přečte inzerát → vybere tři výsledky ze zmapování → koncept → kontrola podle seznamu
    (žádné vymyšlené číslo, půl strany) · ona ho použije na tři přihlášky a po každé ho zlepší · L7.
28. **Veřejná stránka portfolia.** Artefakt nebo vlastní web z případů · ona ji pošle dvěma lidem a podle jejich
    zpětné vazby upraví; zveřejnění jen s jejím souhlasem · L6.

## Agenti
29. **Dva oponenti na výstup.** Náborář a oponent jsou ukázka, jak agenti kontrolují agenty · ona sleduje, kdy
    se shodli a kdy ne · L8 v malém.
30. **Řetěz agentů na hledání.** Plánovač → čtecí agenti na firmy (vidí jen web) → hodnotitel podle
    `moje/trh/role.md` → kritik „proč tahle firma nevyjde“ → pět nejlepších s důvody · ona ověří pět nejlepších
    a zapíše, co kritik změnil · L8.
31. **Wiki zaměstnavatelů v regionu.** Karty firem se zdroji a daty, které čte agent na dopisy i agent na přípravu
    pohovoru · ona hlídá, že každý fakt má odkaz a datum · L9.
32. **Poučení z odmítnutí.** Po každém odmítnutí nové pravidlo do skillu `moje-dopis`; ukázat, že se chyba
    neopakuje · L9.

## Pohovor
33. **Pohovor nanečisto diktováním.** Nejdřív sama, pak hodnotí `naborar` ([pohovor-nanecisto.md](pohovor-nanecisto.md)) ·
    L2 + výjimka „nejdřív sama“.
34. **Délka odpovědí.** Stopkami v telefonu změří, jak dlouho mluví; AI podle přepisu navrhne, co vynechat, aby se
    vešla do 1–2 minut · ona zkrátí sama a změří znovu · L2 · `moje/pohovor.md`.
