# ai-path/levels.md: schválené české věty

- statuses: „prokázáno“ / „skoro“ / „rozpracováno“

## The car story (when they ask "what are levels?")
- start: „Vezmi si, že hledáš ojeté auto. Stejný úkol vypadá na každém levelu jinak.“
- end: „Přesně takhle se dá hledat i práce.“

## L1 Asker · reads everything, once
- level name: „Tazatel“
- shift: „AI v práci smím používat.“
- car: „Zeptáš se, jaké ojeté auto je dobré pro rodinu. Vezmeš první odpověď a jdeš na bazar.“
- trap: „Mně AI nefunguje.“
- second round: „Tohle je špatně, protože…“

## L2 Thinking Partner · reads every answer, iterates
- level name: „Parťák na přemýšlení“
- shift: „První odpověď je koncept. Kvalita je v mé zpětné vazbě.“
- car: „S AI si ujasníš, co potřebuješ: kolik vás jezdí, kolik najezdíš, jaký máš rozpočet. Její první návrh rozporuješ a upřesníš.“
- trap: „Věčný chat“

## L3 Delegator · reads the output against criteria
- level name: „Delegující“
- shift: „Z ‚pomoz mi‘ na ‚udělej tohle, a takhle to posoudím‘.“
- title of the list of AI's mistakes: „V čem se AI v mé práci plete“
- sample brief, job ads: „Z těchto 10 inzerátů udělej tabulku: firma, role, požadavky, uzávěrka; ke každému údaji citát z inzerátu.“
- criterion set beforehand: „Údaj bez citátu se nepočítá.“
- sample brief, online shop: „Napiš popisky k těmto 20 produktům, tón X, nejvýš 60 slov, nic o materiálu, co není v tabulce.“
- sample brief, office: „Ze zápisu z porady vytáhni úkoly: kdo, co, do kdy. Co v zápisu není, nedoplňuj.“
- car: „Zadáš ‚najdi pět aut do mého rozpočtu, ke každému cenu, nájezd a slabiny modelu‘. Předem víš, podle čeho výsledek zkontroluješ, a chyby, které AI
  udělala, si zapíšeš.“

## L4 Context Owner · reads the output, with context
- level name: „Vlastník kontextu“
- profile: „Kdo jsem a co chci“
- shift: „Model je tak dobrý, jak dobrý kontext mu dám. Kontext je majetek, o který se starám.“
- project names: „Hledání práce“ · „Odpovědi zákazníkům“ · „Auto“
- sample rules: „Nikdy nevymýšlej zkušenosti.“ · „Česky, bez frází, nejvýš 150 slov.“
- car: „Máš projekt ‚Auto‘ s rozpočtem, kritérii, tím, co nechceš, a zkušenostmi s minulými auty. Každá nová konverzace na to navazuje.“
- after each task: „Které pravidlo by téhle chybě zabránilo?“

## L5 Tool Operator · reads the actions to approve
- level name: „Operátor nástrojů“
- shift: „Z ‚AI píše, já dělám‘ na ‚AI dělá, já schvaluju‘.“
- sample brief, office: „Co mám příští týden v kalendáři, co koliduje a ke kterým schůzkám chybí podklady v poště?“
- car: „AI čte e-maily od prodejců, zapíše auta do tabulky, navrhne odpovědi a termíny prohlídek v kalendáři. Ty schválíš, co se odešle.“

## L6 Builder · reads the tests
- level name: „Stavitel“
- shift: „Nepotřebuju umět programovat. Potřebuju vědět, co musí být přesné, a otestovat to.“
- car: „AI napíše a spustí kód, který stáhne inzeráty z bazaru do tabulky a spočítá, jestli je cena pod obvyklou cenou na trhu. Ty ověříš, že počítá správně.“

## L7 Automator · reads run logs and alerts
- level name: „Automatizátor“
- shift: „Z ‚spouštím AI‘ na ‚AI běží, když tu nejsem. Moje práce je to navrhnout a vymyslet, co se stane, když to selže.‘“
- car: „Kód běží každé ráno sám, hlídá nové inzeráty a pošle ti jen ty, které splní tvoje kritéria. Když přestane fungovat, dá ti vědět.“

## L8 Agent Architect · reads the critic's decisions
- level name: „Architekt agentů“
- shift: „Jeden agent je pracovník. Já navrhuju tým: role, předávky, kdo koho kontroluje.“
- the critic's questions: „Proč tahle práce za rok zmizí?“ · „Je tenhle inzerát agentury skutečné místo?“
- car: „Plánovač najde všechny relevantní bazary, na každý vznikne kód, který z něj čte data, sběrač stáhne inzeráty, hodnotitel je porovná s trhem (jestli je
  cena pod obvyklou, spočítá kód; AI posoudí jen to, co se spočítat nedá) a kritik zkusí nejlepší tři shodit. Na konci dostaneš nejlepší auto s vysvětlením proč.“
- trap: „Divadlo agentů“

## L9 Knowledge System · reads the lessons and where facts come from
- level name: „Znalostní systém, který roste“
- shift: „Z ‚vyřeš tenhle případ‘ na ‚vyřeš celou třídu případů a ať si to systém pamatuje‘.“
- small company example: „Mozek obchodu“
- car: „Systém si pamatuje, co se naučil: které bazary mají spolehlivé inzeráty, jaké slabiny má který model, které triky prodejců se opakují. Další hledání,
  třeba druhého auta do rodiny, je rychlejší a přesnější.“

## L10 Test-Driven System · reads the scores
- level name: „Systém řízený testy“
- shift: „Nečtu výstupy, čtu skóre. Co neumím ohodnotit, nemůžu předat.“
- reliability number: „Správně v X z N případů“
- labels of past job ads: „sedí / nesedí“
- car: „Máš sadu inzerátů, u kterých jsi sama rozhodla, jestli jsou dobrá koupě. Každá změna hodnotitele se na nich otestuje. Nečteš inzeráty, čteš, jak často
  se systém shoduje s tebou.“

## L11 Self-Improving System · reads the changes the system wrote
- level name: „Systém, který se zlepšuje sám“
- shift: „Z ‚zlepšuju systém‘ na ‚navrhuju, jak se systém zlepšuje sám, a meze toho‘.“
- the rule they approve: „Nový zdroj projde testem, jinak se nezapojí.“
- car: „Systém sám zkouší úpravy hodnotitele a nechá si ty, které mají lepší skóre. Když bazar změní web, sám si opraví kód na čtení dat. Ty schvaluješ
  pravidla, ne každou změnu.“

## L12 Agent Organization · reads the profit and loss statement
- level name: „Organizace agentů“
- shift: „Jsem představenstvo, ne manažer. Určuju cíle, rozpočty, hodnoty a kontrolu a odpovídám za výsledek.“
- car: „Agenti mají rozpočet a hranice, které určíš. Sami jednají s prodejci, vyjednají cenu, domluví prohlídku a prověření historie auta a připraví smlouvu.
  Po koupi hlídají servis a pojištění. Ty rozhoduješ jen to, co je nad stanovenou hranicí.“

## Dimensions outside the levels (0–3 each)
- sample entry in `my/levels.md`: „Úsudek 1 (14. 12., test se 3 chybami: našla 1)“
- no evidence: „zatím nevím“
- `judgment`: „Úsudek“
- `safety`: „Bezpečnost“
- `autonomy`: „Kolik práce AI svěřit“
- `breadth`: „Šíře“
- `measurement`: „Měření“
- `sharing`: „Sdílení“
- `without_ai`: „Umím i bez AI“
- `cost`: „Náklady“
- `taste`: „Vkus“
- `trajectory`: „Růst“
- question for `safety`: „Co by tenhle agent mohl odeslat a komu?“
- question for `autonomy`: „Kterou věc bys AI nedala vůbec a proč?“ → „Kterou bys jí dala celou?“
