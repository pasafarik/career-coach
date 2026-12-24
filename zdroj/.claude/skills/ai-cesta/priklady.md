# Příklady podle oblastí a levelů

**Inspirace, ne nabídka projektů.** Ukaž jeden až tři („hele, tohle třeba jde udělat“) a pak se zeptej, co potřebuje vyřešit ona.
Obecné příklady, ne podle jejího životopisu; přizpůsob je tomu, co ti řekne. Každý řádek: **úkol** → co předá AI →
jak ověří. Číslo v hranaté závorce je level, na kterém se příklad hodí. Střídej oblasti (dimenze Šíře); nejlepší
příklad je vždy její vlastní problém ze zásobníku `moje/projekt/problemy.md`.

## Hledání práce
- [L1] **Přepsat odstavec motivačního dopisu** → AI přepíše → druhé kolo: co je obecné, co chybí.
- [L2] **Životopis proti inzerátu** → AI hraje skeptického náboráře → každé tvrzení cituje životopis nebo inzerát.
- [L2] **Nácvik otázky z pohovoru** → nejdřív odpoví sama, pak AI rozporuje → přepíše vlastními slovy.
- [L3] **Tabulka z 10 inzerátů** (firma, role, požadavky, uzávěrka) → zadání s kritérii → 3 řádky ověří proti inzerátu.
- [L3] **E-mail bývalé kolegyni s prosbou o 20 minut rozhovoru** → AI navrhne tři verze → vybere a upraví; nic
  neodejde bez jejího čtení.
- [L4] **Projekt „Hledání práce“** (životopis, co chce a nechce, pravidla) → každý dopis začíná tam → nová konverzace
  odpoví správně bez vysvětlování.
- [L5] **Tabulka přihlášek z pošty** → agent čte odpovědi firem → 5 řádků ověří proti schránce.
- [L5] **Termíny pohovorů v kalendáři** → agent navrhne, kolize označí → schválí ona.
- [L6] **Volná místa v regionu z otevřených dat** → kód filtruje a kreslí graf → jedno číslo ověří ručně.
- [L6] **Vlastní web s AI portfoliem** → design podle webů, které se jí líbí, AI postaví stránku → dva lidé ji zkusí,
  jedna úprava podle nich (skill `kariera`, vlastni-web.md).
- [L7] **Ranní přehled nových inzerátů** → rutina hlídá vybrané zdroje → log, nahlášené selhání.
- [L8] **Výběr inzerátů týmem agentů** → sběrači, hodnotitel, kritik („proč tahle práce za rok zmizí?“) → zapíše, co
  kritik zamítl.
- [L9] **Wiki zaměstnavatelů v regionu** se zdrojem a datem u každého faktu → čte ji agent na inzeráty i na pohovor.
- [L10] **40 minulých inzerátů označených „sedí / nesedí“** → test hodnotitele → shoda s ní v číslech.

## Kancelář a úřad
- [L1] **Zdvořile odmítnout schůzku** → AI navrhne → druhé kolo na tón.
- [L2] **Příprava na těžký rozhovor** (kolega, zákazník, občan) → AI hraje druhou stranu → zapíše tři odpovědi, které
  fungovaly.
- [L3] **Úkoly ze zápisu z porady** (kdo, co, do kdy) → „co v zápisu není, nedoplňuj“ → kontrola proti zápisu.
- [L3] **Shrnutí dlouhé směrnice na jednu stranu** → u každé věty odkaz na článek → 3 odkazy ověří.
- [L3] **Odpověď na častý dotaz podle pravidel** → zadání s pravidly a zakázanými sliby → kontrola proti pravidlům
  (test C v [pruzkum.md](pruzkum.md)).
- [L4] **Projekt „Odpovědi“** s pravidly, tónem a pěti vzory → nová odpověď bez vysvětlování.
- [L5] **Kalendář na příští týden** → kolize a chybějící podklady z pošty → kontrola dvou schůzek.
- [L6] **Kontrola formulářů nebo tabulek** (chybějící pole, špatná data) → kód označí → schválně vadný řádek musí
  chytit.
- [L7] **Týdenní souhrn otevřených úkolů** → rutina z tabulky → když tabulka chybí, nahlásí to.

## Tabulky a data
- [L2] **Vysvětli mi tenhle vzorec** → AI vysvětlí → zkusí na jednom řádku ručně.
- [L3] **Vyčistit seznam kontaktů** (duplicity, formáty telefonů) → zadání s pravidly → 10 řádků ověří.
- [L5] **Výdaje domácnosti z výpisu z banky** → kategorie → jedna kategorie ručně.
- [L6] **Předplatné, které se ještě platí** → kód najde opakované platby → ověří u dvou plateb ve výpisu.
- [L6] **Graf výdajů po měsících** → kód počítá, model jen popisuje → součet jednoho měsíce ručně.
- [L6] **Porovnání tarifů (energie, telefon) podle vlastní spotřeby** → kód počítá cenu za rok → jeden tarif ručně
  podle ceníku.
- [L9] **Pravidla kategorií, která se učí** (nový obchod → kategorie) → poučení se propisuje do skriptu.

## Pošta a kalendář
- [L3] **Návrh odpovědi na dlouhý e-mail** → zadání: co slíbit smí a co ne → kontrola slibů.
- [L5] **Nezodpovězené e-maily starší než 3 dny** → agent čte → ověří dva, jestli opravdu nemají odpověď.
- [L5] **Plán týdne s pevnými body (práce, rodina, kroužky)** → kalendář + seznam úkolů → ona schválí, co se zapíše.
- [L5] **Pozvánky a termíny ze školy nebo kroužků** → agent vytáhne data do kalendáře → schválení, kontrola jednoho data.
- [L7] **Připomínka s dalším krokem** → rutina mění text podle deníku → jen s jejím souhlasem.

## Weby
- [L1] **Jaké ojeté auto pro rodinu** → první odpověď → (příběh s autem v [levely.md](levely.md)).
- [L3] **Co firma dělá a koho hledá** → AI přečte web firmy → ke každému tvrzení odkaz, dva ověří.
- [L5] **Výtah z kariérní stránky** → stránku přečte agent, který nevidí její soubory (`ctenar`) → odkaz a datum u výtahu.
- [L6] **Inzeráty z kariérní stránky do tabulky** → kód → kontrola „počet řádků > 0“, adresa u každého řádku.
- [L7] **Hlídání nových inzerátů nebo cen** → rutina → hlásí jen nové a selhání.
- [L8] **Hledání ojetého auta** → plánovač, sběrači (nevidí její soubory), hodnotitel, kritik → kritik napadne top 3.

## Učení (NotebookLM a další)
- [L1] **Co je to „koordinátor digitalizace“?** → AI vysvětlí → ověří na dvou inzerátech, co ta role opravdu dělá.
- [L2] **Audio shrnutí nové role** z inzerátů a článků → poslech → kvíz.
- [L2] **Příprava na pohovor z webu a výroční zprávy firmy** → otázky s citacemi → klikne na citace.
- [L3] **Návod nebo smlouva** → otázky, odpovědi s citacemi → jednu odpověď najde ve zdroji sama.
- [L4] **Notebook „Moje obory“** s podklady, který používá opakovaně.

## Domácnost a osobní život
- [L2] **Rozhodnutí o větším nákupu** → AI jako parťák (co potřebuju, rozpočet) → rozporuje první návrh.
- [L3] **Jídelníček na týden z letáku a toho, co je doma** → zadání s omezeními (alergie, čas) → kontrola omezení.
- [L4] **Projekt „Rodinné papíry“** (smlouvy, pojištění, termíny) → otázky s odkazem na dokument.
- [L5] **Termíny plateb a prodloužení smluv do kalendáře** → schválení každé události.
- [L6] **Přehled spotřeby energie z odečtů** → graf → jeden měsíc ručně.

## Malá firma a e-shop
- [L3] **Popisky 20 produktů** z tabulky → „nic, co není v tabulce“ → 5 ověří.
- [L3] **Nejčastější stížnosti z 10 e-mailů zákazníků** → AI seřadí → ke každé citace.
- [L4] **Pravidla vracení a tón odpovědí** jako projekt → odpovědi bez vysvětlování.
- [L6] **Zboží se zásobou pod 3 kusy** z exportu objednávek → kód → schválně vadný řádek.
- [L7] **Denní hlášení o zásobách a nezodpovězených recenzích** → rutina → selhání hlášené.
- [L9] **„Mozek obchodu“** (produkty, dodavatelé, poučení z minulých kampaní) → čtou ho dva agenti.

## Zavádění AI v týmu (cíl programu)
Tady vzniká to, co od ní firmy chtějí: zlepšit práci týmu a doložit to čísly. Když zatím práci nemá, pilot jde
udělat u známé malé firmy, ve spolku nebo ve škole, se svolením.
- [L2] **Co v týmu trvá nejdéle** → AI připraví otázky na 15 minut s kolegou → kolega potvrdí seznam.
- [L3] **Pilot na jednom úkolu** (odpovědi na časté dotazy, zápisy z porad) → zadání se šablonou → čas a chyby
  2 týdny před a 2 týdny po.
- [L3] **Půlhodina pro kolegy: druhé kolo a ověřování** → ukáže na jejich úkolu → kolik z nich to za týden použilo
  (dimenze Sdílení).
- [L4] **Týmový projekt s pravidly a vzory** → nový kolega dostane správnou odpověď bez vysvětlování.
- [L5] **Společná schránka → tabulka požadavků** → 10 řádků ověří → kolik času týdně to ušetřilo.
- [L6] **Týdenní report z exportu** místo ručního přepisování → kontrola součtů → minuty před a po.
- [L7] **Pondělní přehled pro tým**, který běží sám → hlášená selhání → kolik lidí ho čte.
- [L8] **Text pro zákazníky s kritikem** → kritik kontroluje proti pravidlům firmy → kolik chyb zachytil.
- [L9] **„Jak to u nás děláme“ se zdroji** → kolik opakovaných dotazů ubylo.
Každý z nich končí případem v `moje/portfolio/` s dopadem před → po a tím, jak to změřila.
