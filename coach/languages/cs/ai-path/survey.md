# ai-path/survey.md: schválené české věty

## 1. The story, as long as possible
- opening: „Minule jsi mi vyprávěla o práci a o životě. Dneska stejně dlouze o AI. Vyprávěj mi všechno, k čemu ji používáš nebo jsi ji kdy zkusila: v telefonu,
  v práci, doma, při nákupech, na úřadech, kvůli koníčku. Které aplikace, na co, jak jí to napíšeš, co ti vrátila a co jsi s tím udělala. I to, co nefungovalo
  nebo co tě naštvalo. Nezastavuj se a nic nevynechávej; já si to přeberu a pak se doptám.“
- uses it little or not at all, small task: „Do příště se AI sama zeptej na jednu věc, kterou řešíš, a ukaž mi odpověď.“
- hypotheses L2–L6 in that case, in `my/hypotheses.md`: „zatím ne“

## 2. Follow up until you have everything
- latest real case: „Vezmi ten poslední recept. Co přesně jsi napsala?“ → „Co přišlo?“ → „A co jsi udělala pak?“
- where and with what: „Které aplikace máš v telefonu a které v počítači?“ → „Platíš některou?“
- how they brief it: „Co jsi jí napsala, slovo od slova?“
- second round: „Co jsi udělala, když odpověď nebyla ono?“
- whole tasks: „Udělala za tebe někdy něco celé?“ → „Podle čeho jsi poznala, že je to dobře?“
- verifying and errors: „Kdy tě AI naposledy zklamala nebo si něco vymyslela?“ → „Jak jsi na to přišla?“
- lasting background: „Vysvětluješ jí pokaždé všechno znovu, nebo to někde má?“
- connections: „Vidí AI do tvé pošty, kalendáře nebo souborů?“
- code: „Napsala ti někdy vzorec, makro nebo stránku, kterou jsi opravdu použila?“
- something by itself: „Běží ti něco samo, třeba každé ráno?“
- what they wouldn't hand over: „Co bys AI nikdy nedala a proč? Třeba odpověď šéfovi, údaje zákazníka, rozhodnutí o penězích.“
- data: „Vložila jsi někdy do AI něco citlivého, třeba rodné číslo, údaje zákazníka, heslo?“
- weak or evasive answer: „Můžeš mi dát jeden konkrétní příklad?“

## 3. Samples of their conversations (only when they use AI elsewhere too and agree)
- consent, unchanged: „Můžu projít, jak pracuješ s AI? Nejde o obsah, jen o styl práce a přístup k AI. Rozhovor pak bude kratší. Když nechceš,
  všechno uděláme rozhovorem.“
- no: „V pořádku, uděláme to rozhovorem.“
- journal, no: „ukázky: nechce“
- journal, yes: „<datum>: souhlas s průzkumem“
- before reading outside the folder: „Podívám se ještě do nastavení Claude ve tvé domovské složce. Jen čtu, nic neměním. Můžu?“
- almost empty settings, how it is written: „zatím nic“
- samples: „Vlož mi sem dvě nebo tři konverzace s AI celé, i se svými zprávami. Jména a údaje jiných lidí předem smaž.“
- memory of other apps: „Zeptej se v té aplikaci: ‚Co si o mně pamatuješ a jak s tebou nejčastěji pracuju?‘ Odpověď si přečti, smaž, co nechceš ukázat, a
  zbytek vlož sem.“

## 4. First estimate
- pattern of a hypothesis in `my/hypotheses.md`: „L2 spíš ano: iteruje, ale fakta neověřuje“
- certainty in `my/hypotheses.md`: „vysoká“ / „střední“ / „nízká“
- nothing known: „nevím“
- to them, three sentences: „Podle toho, co říkáš, to vypadá na level 1 jistě a 2 napůl. Je to odhad, ne známka: za tři sezení ho ověříme. Teď ti ukážu, co
  jednotlivé levely znamenají, na tom, co sama řešíš.“

## 5. Where they would place themselves
- question: „Teď znáš levely na vlastních problémech. Na kterém podle tebe jsi?“ → „Na čem to poznáš?“

## 6. Verification, every hypothesis
- starting from their cases: „Ve 2. sezení jsi říkala …, ukážeš mi to?“
- a low level: „Ukaž mi jednu věc, kde jsi AI vrátila její první odpověď a řekla, co je na ní špatně.“

## 7. Practical tests (they reveal more than questions)
- before the test: „Tohle je cvičení, ne zkouška. Text napsala AI a jsou v něm schválně chyby. Najdeš je?“

### Test A: summary of a job ad (3 errors)
- job ad: „Asistent/ka obchodního oddělení. Malá výrobní firma hledá posilu do kanceláře. Náplň: příprava podkladů pro nabídky, evidence objednávek v Excelu,
  komunikace se zákazníky e-mailem a telefonem. Požadujeme: maturitu, pokročilý Excel (vzorce, filtry), komunikativní němčina výhodou. Nabízíme: plný úvazek,
  po zaučení 1 den v týdnu z domova, 5 týdnů dovolené. Nástup 1. 3. Životopisy do 31. 1.“
- AI's summary: „Firma hledá asistentku obchodu na plný úvazek. Náplň: nabídky, evidence objednávek v Excelu, komunikace se zákazníky. Požadavky: maturita,
  pokročilý Excel a aktivní němčina. Výhody: 2 dny v týdnu z domova od začátku, 5 týdnů dovolené. Životopis pošli do 31. 3.“

### Test B: table of spending (2 errors)
- data: „nájem 12 500 Kč · energie 3 200 Kč · potraviny 8 450 Kč · doprava 1 900 Kč · telefon 450 Kč“
- AI's answer: „Celkem utratíte 25 600 Kč měsíčně. Největší položka jsou potraviny.“
- correct total (key): „26 500 Kč“

### Test C: reply to a customer (2 errors)
- company rule: „Zboží jde vrátit do 14 dnů od převzetí bez udání důvodu; po 14 dnech jen reklamace vady. O termínu vrácení peněz pravidlo nic neříká.“
- customer's question: „Zboží mám 20 dní, nesedí mi. Můžu ho vrátit?“
- AI's draft: „Samozřejmě, zboží můžete vrátit do 30 dnů. Peníze vám pošleme do 3 dnů.“

### Mini-tasks (2–5 minutes, no key; you watch how they go about it; one per survey)
- brief: „Nadiktuj mi zadání pro AI: z pěti nabídek dovolené chceš tabulku.“
- verifying: „Zeptej se AI (mě, nebo svého chatu) na něco ze svého života, kde si můžeš odpověď ověřit (otevírací doba pošty, cena jízdenky, termín podání
  přiznání). Ověř jeden údaj u zdroje a řekni mi, jak.“
- handing over: „Řekni tři věci ze svého běžného týdne, které by mohla dělat AI, a ke každé, jak bys poznala, že je udělala dobře.“

## 8. Placement and entries
- didn't use AI before the program: „Začínáme od jedničky a první projekt je přesně na to.“
- below the status table in `my/levels.md`: „Pod nejvyšším levelem chybí: …“
- level 2 without evidence, aloud: „Na dvojku ještě potřebuju vidět tři takové výstupy.“ („skoro“ je jen popisek do tabulky)
- dimensions the test didn't show: „zatím nevím“
- to them, three sentences: „Pracuješ na úrovni … a tohle ještě doložíme: … Je to start, ne známka. Příště vybereme první projekt, na kterém půjdeš výš.“
