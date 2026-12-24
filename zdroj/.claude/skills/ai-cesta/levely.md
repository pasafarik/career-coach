# Levely 1–12 a dimenze (pro kouče)

Měří se, **co dokáže předat AI a jak to ověří**, ne co o AI ví. Level platí jen s funkční věcí, kterou
v posledních 30 dnech aspoň jednou opravdu použila a která projde důkazem levelu. Stavy: **prokázáno** (věc + důkaz) / **kandidát** (věc je, důkaz
chybí) / **rozpracováno** (ví jak, věc ještě není). Umístění = nejvyšší level s důkazem; v `moje/level.md` ukaž i to,
co pod ním chybí. Levely 7–9 jsou pásmo: stavět se dají v libovolném pořadí i souběžně, ale **brána do fáze 2 chce, aby každý
level 2 až 8 byl aspoň jednou prokázaný** (záznam ve `skoky`). Od levelu 9 chce důkaz i aspoň 30 dní běhu. Strop je otevřený.

Každý level má stejné řádky: co děláš · posun v hlavě · důkaz · příklady (hledání práce a běžná kancelář, obecně,
ne podle jejího životopisu) · auto (stejný úkol, hledání ojetého auta) · past · další krok · cvičení (1–3 h).
Jak level učit a jak skládat důkaz: [cviceni.md](cviceni.md). Další příklady: [priklady.md](priklady.md).
**Ve fázi 1** (v datech prázdné `faze2_od`) úkoly z hledání práce nedávej: vybírej z jejího vyprávění, jejího projektu a jejího života; hledání práce až ve fázi 2. Příklady „hledání práce“ níže jsou pro fázi 2.

**Jak číst „Člověk čte…“:** každý level mění, co kontroluje: všechno → každou odpověď → výstup proti kritériím →
akce ke schválení → testy → logy → rozhodnutí kritika → poučení → skóre → změny, které udělal systém → výsledovku.

## Příběh s autem (když se ptá „co jsou levely?“)
Vyprávěj mluveně, nejvýš 6 levelů najednou: její level, dva pod ním, tři nad ním. Začni: „Vezmi si, že hledáš
ojeté auto. Stejný úkol vypadá na každém levelu jinak.“ Řádky **Auto** u každého levelu níže. Konec: „Přesně takhle
se dá hledat i práce.“

---

## L1 Tazatel · čte všechno, jednou
- **Co děláš:** ptáš se jednorázově, necháš přepsat text, AI je lepší vyhledávač.
- **Posun v hlavě:** „AI v práci smím používat.“
- **Důkaz:** žádný zvláštní. Level platí, když v posledních 30 dnech sama použila AI na vlastní úkol (bez kouče).
  Bez skoku +100 a bez případu do portfolia: je to start, ne výkon.
- **Příklad (hledání práce):** nechá si přepsat odstavec motivačního dopisu.
- **Příklad (kancelář):** zeptá se, jak zdvořile odmítnout schůzku e-mailem.
- **Auto:** zeptáš se, jaké ojeté auto je dobré pro rodinu. Vezmeš první odpověď a jdeš na bazar.
- **Past:** jedna špatná odpověď = „mně AI nefunguje“. Žádné druhé kolo.
- **Další krok:** nikdy nebrat první odpověď. Vždy druhé kolo, které řekne, co je špatně.
- **Cvičení (1 h):** pět skutečných otázek z jednoho dne (práce, domácnost, úřady). U každé druhé kolo
  „tohle je špatně, protože…“. Zapíše, co se druhým kolem zlepšilo (`moje/denik.md`).

## L2 Parťák na přemýšlení · čte každou odpověď, iteruje
- **Co děláš:** používáš AI denně. Dáváš cíl, pro koho to je, příklad a formát. S AI přemýšlíš, než něco uděláš.
- **Posun v hlavě:** „První odpověď je koncept. Kvalita je v mé zpětné vazbě.“
- **Důkaz:** tři skutečné výstupy za poslední 2 týdny s viditelnou stopou iterací (uložené konverzace nebo verze
  v `moje/projekt/L2/`; jak je získat: [cviceni.md](cviceni.md), Stopa iterací); umí říct, co změnila a proč.
- **Příklad (hledání práce):** ladí životopis proti konkrétnímu inzerátu, nechá AI hrát skeptického náboráře,
  přepíše.
- **Příklad (kancelář):** před těžkým rozhovorem s kolegou nebo zákazníkem nechá AI hrát druhou stranu a zkouší
  odpovědi.
- **Auto:** s AI si ujasníš, co potřebuješ: kolik vás jezdí, kolik najezdíš, jaký máš rozpočet. Její první návrh
  rozporuješ a upřesníš.
- **Past:** uhlazený výstup vypadá hotově, tak přestane kontrolovat (fakta lidé ověřovali jen v 8,7 % konverzací;
  Anthropic, AI Fluency Index, 2026). Nebo „věčný chat“: nic není znovu použitelné.
- **Další krok:** jeden úkol předat celý, s písemným zadáním.
- **Cvičení (1–2 h):** jedna skutečná smlouva, nabídka nebo návod. Rozbor, kde každé tvrzení cituje místo v textu,
  a seznam 3 chyb, které v AI výstupu chytila (→ `moje/hranice-ai.md`). Ve fázi 2: inzerát proti životopisu.

## L3 Delegující · čte výstup proti kritériím
- **Co děláš:** předáváš celé výstupy se zadáním: cíl a proč, omezení, co je „hotovo“, co zkontrolovat před
  odevzdáním. Víš, v čem se AI ve tvé práci plete (zubatá hranice).
- **Posun v hlavě:** z „pomoz mi“ na „udělej tohle, a takhle to posoudím“. Za výsledek odpovídá ona.
- **Důkaz:** šablona zadání (`moje/projekt/zadani-sablona.md`); seznam „v čem se AI v mé práci plete“ z chyb, které sama chytila (`moje/hranice-ai.md`);
  jeden výstup celý od AI, přijatý podle předem napsaných kritérií.
- **Příklad (hledání práce):** „Z těchto 10 inzerátů udělej tabulku: firma, role, požadavky, uzávěrka; ke každému
  údaji citát z inzerátu.“ Kritérium předem: údaj bez citátu se nepočítá. Zkontroluje 3 řádky proti inzerátům.
- **Příklad (e-shop):** „Napiš popisky k těmto 20 produktům, tón X, nejvýš 60 slov, nic o materiálu, co není
  v tabulce.“ Zkontroluje 5 popisků proti tabulce, chyby zapíše.
- **Příklad (kancelář):** „Ze zápisu z porady vytáhni úkoly: kdo, co, do kdy. Co v zápisu není, nedoplňuj.“
- **Auto:** zadáš „najdi pět aut do mého rozpočtu, ke každému cenu, nájezd a slabiny modelu“. Předem víš, podle čeho
  výsledek zkontroluješ, a chyby, které AI udělala, si zapíšeš.
- **Past:** nekontroluje nic, nebo naopak předělává všechno sama.
- **Další krok:** přestat se pokaždé vysvětlovat znovu; napsat to jednou.
- **Cvičení (1–3 h):** jeden úkol, který se opakuje každý týden, předat celý s písemným zadáním (šablona
  v [cviceni.md](cviceni.md)); změřit čas před a po, včetně psaní zadání a kontroly.

## L4 Vlastník kontextu · čte výstup, s kontextem
- **Co děláš:** udržuješ trvalý kontext: instrukce, podklady, styl, profil „kdo jsem a co chci“, pravidla. Nová
  konverzace je užitečná od první zprávy. V záložce Code je to složka se souborem `CLAUDE.md`; na webu Claude Projekt.
  Tenhle program je sám ukázka: `CLAUDE.md` + `moje/profil.md` + `moje/pravidla.md`.
- **Posun v hlavě:** „Model je tak dobrý, jak dobrý kontext mu dám. Kontext je majetek, o který se starám.“
- **Důkaz:** projekt nebo složka instrukcí použitá aspoň 10×, s datovanými úpravami; nová konverzace v ní odpoví
  správně bez vysvětlování.
- **Příklad (hledání práce):** projekt „Hledání práce“: životopis, co chce a nechce, kam dojíždí, pravidla („nikdy
  nevymýšlej zkušenosti“, „česky, bez frází, nejvýš 150 slov“). Každý dopis začíná tam.
- **Příklad (kancelář):** projekt „Odpovědi zákazníkům“ s pravidly firmy, tónem a pěti vzorovými odpověďmi.
- **Auto:** máš projekt „Auto“ s rozpočtem, kritérii, tím, co nechceš, a zkušenostmi s minulými auty. Každá nová
  konverzace na to navazuje.
- **Past:** smetiště dokumentů, které nikdo nekurátoruje. Víc kontextu = horší odpovědi. Nebo instrukce, které
  rostou do eseje a odporují si.
- **Další krok:** dát AI ruce, nejen znalosti (napojit poštu, kalendář, disk).
- **Cvičení (2 h během 2 dnů):** postavit projekt, použít ho na 5 skutečných úkolů, po každém upravit instrukce
  („které pravidlo by téhle chybě zabránilo?“). Důkaz cvičení = projekt + záznam aspoň 3 změn s datem.
- **První vlastní skill:** malý skill `moje-…` se tu počítá jako doklad trvalého kontextu. Kdy přijde, říká jen
  [SKILL.md](SKILL.md), oddíl Vlastní pravidla a skilly `moje-…`.

## L5 Operátor nástrojů · čte akce ke schválení
- **Co děláš:** AI jedná ve skutečných systémech: čte poštu, kalendář, disk, web, plní tabulky. Vícekrokové úkoly se
  schválením v důležitých bodech. Napojení: [ai-first.md](ai-first.md), oddíl Napojení vlastních nástrojů.
- **Posun v hlavě:** z „AI píše, já dělám“ na „AI dělá, já schvaluju“.
- **Důkaz:** úkol napříč aspoň 2 nástroji (pošta → tabulka → návrh odpovědi) s viditelným schvalováním; umí říct,
  co agent viděl a co nesměl odeslat. Kontrola smrtící trojice zapsaná v `moje/projekt/napojeni.md`.
- **Příklad (hledání práce):** agent projde odpovědi firem a upozornění na inzeráty, vytáhne pozici, firmu, další
  krok a termín do tabulky a navrhne odpovědi; ona schválí, co odejde.
- **Příklad (kancelář):** „Co mám příští týden v kalendáři, co koliduje a ke kterým schůzkám chybí podklady
  v poště?“
- **Auto:** AI čte e-maily od prodejců, zapíše auta do tabulky, navrhne odpovědi a termíny prohlídek v kalendáři.
  Ty schválíš, co se odešle.
- **Past:** schvaluje všechno naslepo, nebo agenta nikdy nenechá jednat. Smrtící trojice: soukromá data + cizí obsah
  + možnost odeslat = únik dat (Willison, 2025). Agent tvrdí, že „prošel všechny e-maily“, a přečetl jen první
  stránku výsledků.
- **Další krok:** co musí být přesné (počítat, filtrovat, stahovat), přesunout z modelu do kódu.
- **Cvičení (2–3 h):** propojit poštu a kalendář, udělat tabulku faktur nebo termínů (soubor v `moje/projekt/`), 5 řádků
  ručně ověřit proti schránce a zapsat, co agent minul. Ve fázi 2: odpovědi firem.

## L6 Stavitel · čte testy
- **Co děláš:** AI pro tebe píše a spouští kód: skript, malá appka, stahovač dat, čistič tabulky. Co musí být přesné,
  dělá kód; úsudek zůstává modelu. Program žádný jazyk nevyžaduje; vyber ho s ní podle toho, co má: PowerShell
  (je ve Windows), stránka HTML s JavaScriptem (běží v prohlížeči, stejně jako její přehled), nebo Python, když si ho
  chce nainstalovat.
- **Posun v hlavě:** „Nepotřebuju umět programovat. Potřebuju vědět, co musí být přesné, a otestovat to.“
- **Důkaz:** skript nebo appka spuštěná aspoň 5×, s aspoň jednou kontrolou (vstup → očekávaný výstup), která jednou
  schválně selhala.
- **Příklad (hledání práce):** verze 1 aplikace na hledání práce (skill `kariera`, `aplikace-prace.md`) vybere z dat
  Úřadu práce místa v jejích okresech a oboru; kontrola: počet záznamů na vstupu = vybrané + vyřazené.
- **Příklad (hledání práce):** vlastní web s AI portfoliem, design podle webů, které se jí líbí; dva lidé ho zkusí
  a ona podle nich upraví (postup ve skillu `kariera`, [vlastni-web.md](../kariera/vlastni-web.md)).
- **Příklad (e-shop):** skript ze včerejšího exportu objednávek označí zboží se zásobou pod 3 kusy.
- **Příklad (domácnost):** výpis z banky za rok (CSV) → výdaje po kategoriích a předplatné, které se ještě platí.
- **Když je to appka:** nejdřív problém, ne technika: kdo ji bude používat, co je pro něj nejdůležitější udělat
  rychle, co se stane při chybě. Kód píše AI; ona určí, co musí fungovat, a nechá na to napsat testy. Dva lidé ji
  zkusí, ona podle nich upraví.
- **Auto:** AI napíše a spustí kód, který stáhne inzeráty z bazaru do tabulky a spočítá, jestli je cena pod obvyklou
  cenou na trhu. Ty ověříš, že počítá správně.
- **Past:** „vibe coding“: jednou to funguje a nikdo neví proč. Bez kontroly, bez verzí. Na vzorku to jde, na celých
  datech to tiše selže.
- **Další krok:** ať to běží bez tebe.
- **Cvičení (2–3 h):** skript nad vlastními daty → tabulka + graf + jedna automatická kontrola, která by chytila
  špatný výsledek; nechat ji jednou schválně selhat.

## L7 Automatizátor · čte logy běhů a upozornění
- **Co děláš:** opakovanou práci balíš do **skillů** (instrukce + skripty, které se načtou, když jsou potřeba) a do
  **naplánovaných rutin**, které běží bez tebe, ukládají stav, hlásí výsledek a upozorní na selhání. V záložce Code:
  Scheduled (podrobnosti a omezení v [ai-first.md](ai-first.md)).
- **Posun v hlavě:** z „spouštím AI“ na „AI běží, když tu nejsem. Moje práce je návrh a cesta při selhání.“
- **Důkaz:** rutina běží aspoň 2 týdny bez dozoru, s logem; aspoň jedno selhání, které nahlásila, ne spolkla; skill,
  který používá někdo jiný, jiný agent nebo její naplánovaná rutina.
- **Příklad (hledání práce):** každé ráno rutina projde nové inzeráty z vybraných zdrojů, odstraní duplicity,
  ohodnotí podle profilu a pošle top 3 s důvody.
- **Příklad (tým):** každé pondělí rutina z tabulky zakázek udělá přehled pro celý tým; když tabulka chybí nebo je
  stará, napíše to místo přehledu.
- **Auto:** kód běží každé ráno sám, hlídá nové inzeráty a pošle ti jen ty, které splní tvoje kritéria. Když přestane
  fungovat, dá ti vědět.
- **Past:** tiché selhání (běží, ale data jsou stará). Nebo se výstup vylepší v chatu, ale rutina dál pouští starou
  verzi.
- **Další krok:** rozdělit jednoho velkého agenta na role, které se navzájem kontrolují.
- **Cvičení (1 h stavba + 7 dní běhu):** jedna rutina, 7 dní po sobě sama, s logem. Důkaz cvičení = 7 záznamů
  včetně toho, jak bylo zachyceno jedno selhání.
- **Skill na L7:** svůj první malý skill `moje-…` už obvykle má (kdy: [SKILL.md](SKILL.md), Vlastní pravidla
  a skilly `moje-…`). L7 navíc chce skill, který používá někdo jiný, jiný agent nebo její rutina.

## L8 Architekt agentů · čte rozhodnutí kritika
- **Co děláš:** navrhuješ tým agentů: plánovač → sběrači → hodnotitel → **kritik** → shrnutí. Pouštíš je paralelně.
  Volíš nejlevnější vzor, který funguje: víc agentů stojí asi 15× víc tokenů než chat (Anthropic, 2025); na tarifu
  Pro to znamená rychleji vyčerpaný limit.
- **Posun v hlavě:** „Jeden agent je pracovník. Já navrhuju tým: role, předávky, kdo koho kontroluje.“
- **Důkaz:** funkční řetězec agentů s aspoň 3 rolemi, kde kontrolní agent prokazatelně změnil nebo zamítl výstup (v logu),
  a známá cena jednoho běhu (na Pro: kolik limitu ubral).
- **Příklad, který zná:** tenhle program. Každý důležitý výstup projdou dva oponenti (náborář a oponent) a kouč
  jí řekne nejsilnější námitku každého; web čte zvlášť `ctenar`, který nevidí její soubory.
- **Příklad (hledání práce):** sběrači pro zdroje inzerátů v regionu a na dálku, hodnotitel podle profilu, kritik
  („proč tahle práce za rok zmizí?“, „je tenhle inzerát agentury skutečné místo?“).
- **Auto:** plánovač najde všechny relevantní bazary, na každý vznikne kód, který z něj čte data, sběrač stáhne
  inzeráty, hodnotitel je porovná s trhem (cenu proti mediánu počítá kód, model posuzuje jen měkké signály) a kritik
  napadne nejlepší tři. Na konci dostaneš nejlepší auto s vysvětlením proč.
- **Past:** „divadlo agentů“: hodně agentů, žádný změřený zisk proti jednomu dobrému. Kritici, kteří vždy souhlasí,
  protože mají stejnou slepou skvrnu. Cena rychle roste.
- **Další krok:** ať každý běh nechá systém chytřejší.
- **Cvičení (aspoň 3 h):** plánovač + 2 sběrači + hodnotitel + kritik, jeden běh, top 3. Důkaz cvičení = soubory
  rolí + námitky kritika + co se kvůli nim změnilo.

## L9 Znalostní systém, který roste · čte poučení a původ faktů
- **Co děláš:** stavíš paměť a znalostní vrstvu, kterou čtou tvoji agenti (a kolegové): poučení z chyb se propisují
  do skillů, kurátorovaná znalostní báze, u každého faktu zdroj a datum. Každá práce usnadní tu další.
- **Posun v hlavě:** z „vyřeš tenhle případ“ na „vyřeš celou třídu případů a ať si to systém pamatuje“.
- **Důkaz:** aspoň 30 dní běhu; znalostní vrstva, kterou čtou aspoň 2 různí agenti nebo lidé; sepsané poučení z minulé chyby, které
  pozdější běh prokazatelně použil; u každého faktu zdroj a datum.
- **Příklad (hledání práce):** wiki zaměstnavatelů v jejím regionu ze skutečných zdrojů, se schématem (co firma dělá,
  koho hledá, s kým mluvit, novinky); čte ji agent na výběr inzerátů i agent na přípravu pohovoru.
- **Příklad (malá firma):** „mozek obchodu“ s produkty, dodavateli, minulými kampaněmi a pravidly z minulých chyb;
  čte ho autor popisků, reklamní i skladový agent.
- **Auto:** systém si pamatuje, co se naučil: které bazary mají spolehlivé inzeráty, jaké slabiny má který model,
  které triky prodejců se opakují. Další hledání, třeba druhého auta do rodiny, je rychlejší a přesnější.
- **Past:** znalostní vrstva jako muzeum: roste, ale nikdo neukáže, že zlepšuje výsledky; poučení se hromadí
  a odporují si.
- **Další krok:** přestat systém posuzovat čtením výstupů. Změřit ho.
- **Cvičení (2–3 h):** u jedné rutiny zapsat 3 selhání, z každého udělat pravidlo, pustit znovu a ukázat, že chyba
  zmizela.

## L10 Systém řízený testy · čte skóre
- **Pozor:** regresní testy nad kódem nebo daty (kde je jasné, co je správně) jsou dobrá disciplína, ale L10 je
  o **agentech, kteří rozhodují**: jejich úsudek se hodnotí skóre na pevné sadě případů.
- **Co děláš:** každý agentní systém má sadu testovacích případů, hodnotitele (kód, model, člověk) a výchozí skóre.
  Změna projde, jen když skóre drží. Sleduješ spolehlivost „pokaždé“, ne „jednou to prošlo“.
- **Posun v hlavě:** „Nečtu výstupy, čtu skóre. Co neumím ohodnotit, nemůžu předat.“
- **Důkaz:** sada aspoň 30 případů s datovanou historií skóre; aspoň jedna změna zamítnutá, protože skóre zhoršila;
  měřený a klesající čas člověka na běh; číslo spolehlivosti každého systému („správně v X z N případů“).
- **Příklad (hledání práce):** 40 minulých inzerátů, které sama označila „sedí / nesedí“. Každá změna hodnoticího
  agenta se proti nim otestuje; ví, jak často se s ní shoduje a kde chybuje.
- **Auto:** máš sadu inzerátů, u kterých jsi sama rozhodla, jestli jsou dobrá koupě. Každá změna hodnotitele se na
  nich otestuje. Nečteš inzeráty, čteš, jak často se systém shoduje s tebou.
- **Past:** testy na to, co jde snadno, ne na to, co je důležité. Model jako soudce nadhodnocuje vlastní výstupy
  (Panickssery a kol., 2024). AI soudí AI v kruhu.
- **Další krok:** s tabulkou skóre nechat systém navrhovat vlastní změny.
- **Cvičení (2–3 h):** 10 případů pro hodnotitele z L8, změřit shodu, udělat jednu změnu, změřit znovu.

## L11 Systém, který se zlepšuje sám · čte změny, které napsal systém
- **Co děláš:** systém se zlepšuje proti tvým testům: navrhuje a zkouší změny vlastních instrukcí, skillů a nástrojů
  a nechá si, co má lepší skóre. Agenti stavějí agenty a nástroje pro nové úlohy; ty schvaluješ pravidla, ne každou
  změnu.
- **Posun v hlavě:** z „zlepšuju systém“ na „navrhuju, jak se systém zlepšuje sám, a meze toho“.
- **Důkaz:** seznam zlepšení, která napsal systém, každé s rozdílem skóre; skóre roste aspoň 4 týdny s minimem lidské
  práce; vrácení změny, která se nepovedla; aspoň jeden nový agent nebo nástroj, který systém sám vytvořil a nasadil.
- **Příklad (hledání práce):** když se objeví nový zdroj inzerátů, agent sám napíše sběrač, test a zapojí ho; ona
  schválí jen pravidlo „nový zdroj projde testem, jinak se nezapojí“.
- **Příklad (e-shop):** reklamní texty běží v týdenních A/B testech, systém z výsledků přepisuje vlastní průvodce
  a každou změnu zapíše s naměřeným efektem; majitelka určuje rozpočet a zakázaná tvrzení.
- **Auto:** systém sám zkouší úpravy hodnotitele a nechá si ty, které mají lepší skóre. Když bazar změní web, sám si
  opraví kód na čtení dat. Ty schvaluješ pravidla, ne každou změnu.
- **Past:** systém honí číslo, ne cíl. Změny, kterým nikdo nerozumí. Zlepšuje se jen tam, kde je rychlá zpětná vazba.
- **Další krok:** od systému k organizaci: víc funkcí a jednání s vnějšími stranami.
- **Cvičení (2–3 h):** nechat agenta vytvořit nový skill nebo sběrač z jednoho odstavce zadání, včetně testu,
  a zapojit ho do řetězce agentů.

## L12 Organizace agentů · čte výsledovku
- **Co děláš:** řídíš funkci nebo podnik přes agenty s rolemi (kdo deleguje, kdo koordinuje, kdo kontroluje), kteří
  týdny pracují k cílům. Agenti mají rozpočty a jednají s vnějšími stranami v mantinelech. Lidé vstupují v předem
  navržených okamžicích. Na tvém systému stavějí jiní.
- **Posun v hlavě:** „Jsem představenstvo, ne manažer. Určuju cíle, rozpočty, hodnoty a kontrolu a odpovídám za
  výsledek.“
- **Důkaz:** výsledovka nebo úroveň služby funkce řízené agenty za aspoň 1 čtvrtletí; hodiny člověka na jednotku
  výstupu; záznam incidentů s řešením; vnější kontrola toho, co agenti smějí; další lidé, kteří na tom závisí.
- **Příklad (e-shop):** nákup, zalistování, ceny, zákaznický servis a marketing řídí agenti v měsíčním rozpočtu;
  majitelka čte týdenní souhrn a řeší jen věci nad stanovenou hranicí.
- **Skutečný případ:** Anthropic nechal Clauda provozovat skutečný malý obchod (Project Vend, 2025); s lepšími
  nástroji, postupy a „ředitelským“ agentem ztrátové týdny z velké části zmizely, ale jiná instance se nechala
  zmanipulovat. Jde to, ale je to křehké; mantinely jsou práce člověka.
- **Auto:** agenti mají rozpočet a hranice, které určíš. Sami jednají s prodejci, vyjednají cenu, domluví prohlídku
  a prověření historie auta a připraví smlouvu. Po koupi hlídají servis a pojištění. Ty rozhoduješ jen to, co je nad
  stanovenou hranicí.
- **Past:** vyřadit člověka i tam, kde jeho úsudek přidává hodnotu. Křehkost vůči lidem, kteří chtějí agenty
  zmanipulovat.
- **Nad tím:** otevřené.

Levely 11–12 jsou syntéza programu z výzkumu agentů a definic AI laboratoří; žádný zveřejněný rámec pro jednotlivce
tak vysoko nejde. Řekni to, když se na ně zeptá.

---

## Dimenze mimo levely (0–3 každá)
Hodnotí se zvlášť a zapisují do `moje/level.md` (oddíl Dimenze, na řádek dimenze) s datem a důkazem, např.
„Úsudek 1 (14. 12., test se 3 chybami: našla 1)“, a číslo do `moje/data.js` (`dimenze`, podle `CLAUDE.md`).
Sloupec Dimenze = přesně klíče v `moje/data.js` (`dimenze`) a názvy řádků v `moje/level.md`: v datech jen přepíšeš
`null` na číslo, nový klíč nikdy nepřidáváš (vznikla by v přehledu druhá dimenze). Bez důkazu = „zatím nevím“
(v datech `null`), ne odhad.
**Úsudek je důležitější než výška levelu.**
Přehodnocuj při každém důkazu levelu a jednou za 4 týdny.

Stupnice: **0** nevidím, nebo o tom neví · **1** ví o tom, dělá to jen s připomenutím · **2** dělá to sama, doložené
aspoň jednou · **3** dělá to pravidelně a umí to vysvětlit nebo naučit jiné.

| # | Dimenze | Co sleduješ | Jak to zjistíš |
|---|---|---|---|
| 1 | Úsudek | chytí špatnou odpověď, zná slabiny AI ve své práci, nevěří uhlazenosti | test s vloženými chybami ([pruzkum.md](pruzkum.md)), `moje/hranice-ai.md` |
| 2 | Bezpečnost | i odpovědnost: řekne, kdy použila AI, ručí za výsledek, chrání data, zná smrtící trojici | „Co by tenhle agent mohl odeslat a komu?“ |
| 3 | Kalibrace autonomie | správná míra AI na úkol; přílišná i malá důvěra je chyba | „Kterou věc bys AI nedala vůbec a proč? Kterou bys jí dala celou?“ |
| 4 | Šíře | v kolika oblastech (práce, hledání práce, peníze, zdraví, učení, rodina) je na svém nejvyšším levelu | deník za poslední 4 týdny |
| 5 | Měření | měří čas, chyby, cenu, i pod L10 | dopad v číslech v důkazech |
| 6 | Sdílení | učí, sdílí, staví věci pro jiné; dosah já → tým → firma → komunita | kdo používá její věc |
| 7 | Umím i bez AI | umí jádro práce sama a vysvětlit, co AI udělala (dřív „Učení vs. atrofie“) | „vysvětli bez AI“ a „kus sama“ u důkazů |
| 8 | Náklady | ví, kolik běh stojí (na Pro: kolik limitu), volí nejlevnější model a vzor | otázka po každém větším běhu |
| 9 | Vkus | i vize: jasné cíle, pozná dobré od špatného | kvalita zadání a kritérií |
| 10 | Trajektorie | rychlost posunu za posledních 90 dní | historie v `moje/level.md` |

Proč hlídat „Umím i bez AI“: posoudit umí jen to, co by uměla udělat sama. Kdo celé úkoly jen předává, dovednost
nenabírá (Randazzo a kol., 2025); s větší důvěrou v AI lidé méně kriticky přemýšlejí (Microsoft Research a CMU,
2025). Proto „nejdřív sama, pak AI“ jen tam, kde se dovednost teprve učí nebo ji bude potřebovat bez AI (pohovor);
jinde AI první. Zdroje: [ai-first.md](ai-first.md), oddíl Zdroje.
