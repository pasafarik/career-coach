# Pohovory: nejdřív trénink, pak kam chce (K8 až K10)

**Pořadí:** asi 5 tréninkových pohovorů → pozice, které opravdu chce → rozhodnutí. Na první pohovor na vysněné místo se
nejde trénovat. **Než začne:** LinkedIn aktuální a aspoň 2 ukázky portfolia, které umí říct za 2–3 minuty (K6), a
společná část o ní ([priprava-na-roli.md](priprava-na-roli.md)). Pozvánka, která přijde sama, má přednost i bez toho.

## Tréninkové pohovory (K8)
**Proč:** pohovor je dovednost. Nanečisto s koučem naučí odpovědi, skutečný člověk naučí tempo, ticho, nečekané otázky
a nervy. Zároveň se dozví, jak to v těch rolích chodí. **Cíl je pět** (pravidlo programu, ne výsledek výzkumu); dřív skončete, když je
z posledních dvou rozborů vidět, že odpovědi drží, nebo když 6 týdnů od první přihlášky pozvánky nechodí (navrhnout to smíš i ty).

**Které firmy označit `trenink`** (vybírá ona, z databáze):
- role podobná těm, které chce, ale firma, místo nebo podmínky, kvůli kterým by tam spíš nešla;
- **ne** firma označená `chci`, ani její sesterská firma nebo stejná personalistka (v menším regionu se lidé znají);
- aspoň jedna věc, kterou se tam opravdu chce dozvědět nebo která by mohla změnit její názor. Bez toho je to jen
  ztracený čas firmy a místo, které mohl dostat někdo jiný.

**Fér vůči firmě:** o sobě říká pravdu, chodí připravená, a když už ví, že nechce, poděkuje a včas odstoupí. Aspoň jednou ať zkusí
i druhé kolo, když ji pozvou a ještě není rozhodnutá. Když ji pozice začne zajímat, přeznačí ji na `chci`.

**Jak se k nim dostane:** označí 10–15 pozic `trenink` (ne každá přihláška vede k pohovoru; počet uprav podle odpovědí) → pošle
přihlášky ([plan-hledani.md](plan-hledani.md), Přihlášky) → po pozvánce postup níže.

**Postup u každé firmy:** část pro pozici a otázky ([priprava-na-roli.md](priprava-na-roli.md)) → jedno kolo nanečisto
([pohovor-nanecisto.md](pohovor-nanecisto.md)) → pohovor → rozbor týž den → **jedna věc**, kterou příště udělá jinak.
Začni firmou, na které nejmíň záleží.

## Nahrávka (a zápis, když nejde)
**Nahrávej každý pohovor, kdykoli to jde.** Podrobnosti se po pohovoru rychle ztrácejí; v přepisu je vidět, co řekli doopravdy.
- **Online:** Voicenotes na počítači (Mac i Windows) nahraje hovor a udělá přepis bez robota v hovoru. Zdarma přepíše
  nejvýš 30 minut jedné schůzky a 200 minut měsíčně; delší pohovor chce placený měsíc (9 USD, voicenotes.com, ověřeno
  23. 12. 2026). Historie je zdarma jen 14 dní, přepis ulož do složky ještě ten den. **Češtinu a zvuk druhé strany vyzkoušej den předem** na hovoru s někým známým.
- **Osobně nebo po telefonu:** diktafon v mobilu. Přepis: soubor nahrát do Voicenotes (zdarma 3 měsíčně), nebo to, co umí
  telefon.
- **Jestli to zmíní, rozhodne ona podle situace.** Neříkej, že to oznámit musí, a nenaváděj ji, ať to tají. Před první
  nahrávkou jí řekni, co víme, ať se rozhoduje s celým obrázkem:
  „Říct to je v pořádku; zapisovače pohovorů mají k dispozici i firmy. Stačí mezi řečí: ‚Dělám si záznam, ať si nemusím psát, jen na
  vlastní poznámky.‘ Pak je to bez problému. Když to nezmíníš, je to v Česku nejasné: pracovní hovory soudy zpravidla neberou
  jako soukromé, ale tajné nahrávání soukromého rozhovoru označil Ústavní soud za hrubý zásah. Rozhodnutí přímo o pohovoru jsme
  nenašli. S někým z Německa nahrávej jen se souhlasem, tam je to trestné. Jak to uděláš, je na tobě.“
- **Když nahrávka není** (řekli ne, nebo se to nehodí), nic se neztratí: **hned po pohovoru, nejpozději druhý den** nadiktuje všechno, co si
  pamatuje, popořadě: na co se ptali, co odpověděla, co řekli o práci, čísla, co slíbili, jaký měla pocit. Kouč se pak doptá na
  to, co chybí.
- **Kdo záznam uvidí:** zvuk zpracuje služba Voicenotes a přepis Claude; to jí řekni. Nikomu dalšímu ho neposílá a nikde
  nezveřejňuje. Po rozboru zvuk i přepis smaže i ve Voicenotes.
- **Soubory:** přepis jako text do `moje/prace/pozice/<id>-prepis.md` (Write). Jména lidí z firmy zkrať na roli („šéf
  týmu“); po rozboru stačí nechat výtah a přepis smazat.

## Po pohovoru (ještě ten den)
1. **Ona první, bez přepisu:** „Co šlo? Na čem ses zasekla? Co tě překvapilo?“
2. **Přepis nebo zápis.** Najdi v něm: otázky, které padly; odpovědi delší než 2 minuty nebo bez příkladu; na co se
   zapomněla zeptat; co řekli o náplni, týmu, penězích, AI. Cituj, nedomýšlej.
3. **Zpátky do databáze** (`moje/prace/databaze.js`): odhad náplně přepiš tím, co řekli; doplň známky u kritérií, na která
   teď zná odpověď, s faktem a „pohovor“ s datem v `proc`; `z_pohovoru` s datem; stav, další krok a kdy se ozvou. **Ona každý řádek potvrdí.** Co se změnilo proti
   odhadu, řekni nahlas: podle toho se zpřesní i odhady u podobných pozic.
4. **Zpátky do přípravy:** odpovědi do tabulky otázek v souboru pozice; nová otázka od nich do `moje/prace/o-mne.md`
   (Těžké otázky); co se dozvěděla o roli, do její karty (`moje/trh/role-zblizka/`).
5. **Jedna věc na příště** a jedno kolo nanečisto jen na ni. Zápis do souboru pozice nad `<!-- NOVY-ZAPIS -->`.
6. **Poděkování** do druhého dne: koncept podle jejího zadání, odešle ona.
7. **Data:** zvyš `kariera.pohovory` v `moje/data.js`; při prvním (počet byl 0) skok `kariera` „první pohovor: [firma]“.
   Záznam dne `vystup`. Tréninkový pohovor se počítá stejně.

Po třetím pohovoru porovnej výtahy a rozbory (level 9 v malém): které otázky se opakují, kde odpovědi pořád trvají dlouho, na co
firmy reagují nejlíp. Poučení do `moje/prace/o-mne.md`.

## Pohovory, kam chce (K9)
- Stejný postup, víc přípravy: aktuální karta firmy, někdo zevnitř na 20 minut ([kontakty-postup.md](kontakty-postup.md)), návrh
  pro firmu na jednu stranu ([trh-a-firmy.md](trh-a-firmy.md)), dvě kola nanečisto v různé dny.
- Pozice `chci` nepouštěj všechny naráz: začni druhou nejlepší, ne první.
- Souběžné pohovory plánuj tak, aby nabídky mohly přijít ve stejném týdnu; pak je co porovnávat.
- **Odmítnutí:** [plan-hledani.md](plan-hledani.md), Odmítnutí a ticho. V databázi `odmitnuto` a důvod, je-li známý.

## Rozhodnutí o nabídce (K10)
1. **Nabídka písemně.** Skok `kariera` „nabídka: [firma]“, stav `nabidka`. Podmínky do souboru pozice: mzda,
   úvazek, místo, nástup, zkušební doba, do kdy odpovědět. **Je jen jedna:** požádej o odklad, když běží jiný pohovor, a porovnej ji podle
   kritérií s nejlepší rozjednanou pozicí a s možností hledat dál.
2. **Kritéria z K5, nová nepřidávej:** jinak se podvědomě vybírá podle toho, co už se líbí. Když je opravdu potřeba nové, ohodnoť podle
   něj všechny nabídky.
3. **Každé kritérium zvlášť,** u všech nabídek vedle sebe, s faktem, odkud to víme. Celkový dojem až nakonec; stejný
   postup doporučuje Daniel Kahneman pro velká rozhodnutí.
4. **Prázdná místa:** co ještě nevíme a změnilo by to výsledek? Zavolat a zeptat se je v pořádku; odhad nestačí.
5. **Rozpor dojmu a čísel je informace.** „Tabulka říká A, ty chceš B. Co tabulka nevidí?“ Buď chybí kritérium, nebo špatná váha.
6. **Oba oponenti** (`sonnet`) na soubor pozice a kritéria, k tomu aspoň jeden tvůj protiargument. Doporuč probrat to
   s člověkem, kterému věří.
7. **Vyjednávání:** peníze, úvazek a práci z domova až po nabídce. V ČR obvykle z domova pracuje 6,6 % zaměstnaných
   a zkrácený úvazek má 13,1 % žen, méně než v EU (28,2 %) (Eurostat 2025).
8. **Rozhodne ona.** Rozhodnutí a tři důvody do `moje/plan.md` těsně nad `<!-- NOVA-ODCHYLKA -->`. Ostatním firmám poděkuje. Přijme-li,
   stav `prijato`; odmítne-li, `odstoupila` a zpátky do K9.
