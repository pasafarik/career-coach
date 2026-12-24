# Jak používáš AI a kde jsi (2. a 5. sezení)

Dvě části se sezeními mezi nimi: ve 2. sezení **sbíráš** (dlouhé vyprávění o všem, jak AI používá) a hned z toho
uděláš **první odhad levelu**. Ve 3. a 4. sezení jí na jejích problémech ukážeš, co AI umí ([co-ai-umi.md](co-ai-umi.md)).
V 5. sezení odhad **ověříš** a zapíšeš startovní level. Nejde o obsah její práce, jen o styl: jak AI zadává, jestli
iteruje, jestli ověřuje, co předává a co ne.

Proč nejdřív vyprávění, a ne test: z posledních skutečných případů poznáš víc než z otázky „jak dobře umíš AI“.
Co o sobě říká, je tvrzení; level se zapíše až po ověření a důkazu.

# Část 1: jak používáš AI (2. sezení)
Zabere 30–60 minut podle toho, kolik vypráví; do hodiny pokračujte 3. sezením.

## 1. Vyprávění, co nejdelší
„Minule jsi mi vyprávěla o práci a o životě. Dneska stejně dlouze o AI. Vyprávěj mi všechno, k čemu ji používáš
nebo jsi ji kdy zkusila: v telefonu, v práci, doma, při nákupech, na úřadech, kvůli koníčku. Které aplikace, na co,
jak jí to napíšeš, co ti vrátila a co jsi s tím udělala. I to, co nefungovalo nebo co tě naštvalo. Nezastavuj se
a nic nevynechávej; já si to přeberu a pak se doptám.“
- Připomeň mikrofon u pole na zprávu: mluvit je rychlejší než psát.
- **Používá ji málo nebo vůbec:** v pořádku, je to taky odpověď. Zeptej se, co zkusila, proč přestala, co viděla
  u jiných a čeho se bojí. Hypotézy L2–L6 = „zatím ne“. Dej jí malý úkol: „Do příště se AI sama zeptej na jednu věc, kterou
  řešíš, a ukaž mi odpověď.“ (Tím je level 1 hotový.) Zapiš ho jako závazek do `moje/level.md`. Téma je rychle hotové, do hodiny pokračujte hned třetím.

## 2. Doptávej se, dokud nemáš všechno
Jako v rozhovoru: jedna otázka naráz, nečísluj je, řekni proč se ptáš. Ber **poslední skutečný případ**, ne obecný popis:
„Vezmi ten poslední recept. Co přesně jsi napsala? Co přišlo? A co jsi udělala pak?“ Projdi v duchu tenhle seznam
a ptej se jen na to, co ve vyprávění nezaznělo. Hotovo je, až má každý řádek konkrétní případ, nebo jasné „to nedělám“.

| Co chceš vědět | Na co se zeptat, když to nezaznělo | Co to říká |
|---|---|---|
| kde a čím | „Které aplikace máš v telefonu a které v počítači? Platíš některou?“ | šíře |
| jak zadává | „Co jsi jí napsala, slovo od slova?“ | L1–L3, vkus |
| druhé kolo | „Co jsi udělala, když odpověď nebyla ono?“ | L2 |
| celé úkoly | „Udělala za tebe někdy něco celé? Podle čeho jsi poznala, že je to dobře?“ | L3 |
| ověřování a chyby | „Kdy tě AI naposledy zklamala nebo si něco vymyslela? Jak jsi na to přišla?“ | úsudek |
| trvalé podklady | „Vysvětluješ jí pokaždé všechno znovu, nebo to někde má?“ | L4 |
| napojení | „Vidí AI do tvé pošty, kalendáře nebo souborů?“ | L5 |
| kód | „Napsala ti někdy vzorec, makro nebo stránku, kterou jsi opravdu použila?“ | L6 |
| něco samo | „Běží ti něco samo, třeba každé ráno?“ | L7 a výš |
| co by nedala | „Co bys AI nikdy nedala a proč? Třeba odpověď šéfovi, údaje zákazníka, rozhodnutí o penězích.“ | kalibrace |
| data | „Vložila jsi někdy do AI něco citlivého, třeba rodné číslo, údaje zákazníka, heslo?“ Bez soudu. | bezpečnost |

Co jako důkaz levelu platí a co ne: [diagnostika.md](diagnostika.md). Slabou nebo vyhýbavou odpověď rozporuj: „Můžeš
mi dát jeden konkrétní příklad?“

## 3. Ukázky jejích konverzací (jen když AI používá i jinde a souhlasí)
Souhlas přesně takhle, beze změny:
„Můžu projít, jak se svým Claude pracuješ? Nejde o obsah, jen o styl práce a přístup k AI. Rozhovor pak bude
kratší. Když nechceš, všechno uděláme rozhovorem.“
- **Ne:** „V pořádku, uděláme to rozhovorem.“ Nic nevysvětluj, nepřemlouvej, o ukázky nežádej; do deníku „ukázky: nechce“.
- **Ano:** zapiš do `moje/denik.md` „<datum>: souhlas s průzkumem“. Platí jen pro tenhle průzkum; na nové zdroje
  (pošta, disk) se ptáš znovu.
- **Co vidíš a co ne** (řekni to jednou větou předem): vidíš soubory v téhle složce a s jejím povolením nastavení
  Claude Code v domovské složce (`~/.claude/`: její pokyny, skilly, naplánované úlohy). Před čtením mimo složku
  ohlas dotaz na povolení: „Jen se podívám, co tam máš; nic neměním. Klikni na Allow (nebo podobné tlačítko).“
  Konektory, které si připojila na claude.ai, se objeví i v záložce Code (code.claude.com/docs/en/mcp, ověřeno
  13. 12. 2026); nic přes ně nečti, jen zjisti, které jsou. **Nevidíš** chaty na claude.ai, v ChatGPT, Gemini ani
  jinde, jejich paměť, poštu ani disk. U nováčka je skoro prázdno; zapiš „zatím nic“, ne „neví nic“.
- **2–3 ukázky:** „Vlož mi sem dvě nebo tři konverzace s AI celé, i se svými zprávami. Jména a údaje jiných lidí
  předem smaž.“ Když neví, jak zkopírovat: označit text myší, Ctrl + C (Mac Cmd + C) a vložit sem. Ukázku, ke které se
  budeš vracet, ulož nástrojem Write do `moje/zmapovani/ukazky/<datum>-<co>.md`.
- **Paměť jiných aplikací:** „Zeptej se v té aplikaci: ‚Co si o mně pamatuješ a jak s tebou nejčastěji pracuju?‘
  Odpověď si přečti, smaž, co nechceš ukázat, a zbytek vlož sem.“
- **Na co se díváš** (ne na obsah): dává cíl, pro koho, příklad, formát? Iteruje, nebo bere první odpověď? Rozporuje?
  Ověřuje fakta a čísla? Předává celé úkoly, nebo kousky? Opakuje stejné instrukce?

## 4. První odhad
- Do `moje/hypotezy.md` (nad `<!-- NOVA-HYPOTEZA -->`) řádek na každý level L1–L6 a na dimenze, o kterých něco víš:
  hypotéza konkrétně („L2 spíš ano: iteruje, ale fakta neověřuje“, ne „pokročilá“), důkaz (případ a datum), jistota
  (vysoká = soubor; střední = konkrétní případ; nízká = jen tvrzení). O čem nevíš nic, napiš „nevím“.
- **Jí třemi větami:** „Podle toho, co říkáš, to vypadá na level 1 jistě a 2 napůl. Je to odhad, ne známka: za tři
  sezení ho ověříme. Teď ti ukážu, co jednotlivé levely znamenají, na tom, co sama řešíš.“
- **Zápis:** vyprávění doslova do `moje/zmapovani/ai-vypraveni.md` (nový soubor, Write, zakončený
  `<!-- NOVY-ZAPIS -->`); tvrzení o sobě do `moje/profil.md`; nové problémy, které zazněly, do
  `moje/projekt/problemy.md` ([projekty.md](projekty.md)); deník „Téma: jak používáš AI“; záznam dne (`vystup`, `ai`).

# Část 2: kde jsi s AI (5. sezení)
Zabere asi 30 minut; do hodiny pokračujte výběrem projektu (6. sezení).

## 5. Kam by se zařadila sama
„Teď znáš levely na vlastních problémech. Na kterém podle tebe jsi a na čem to poznáš?“ Zapiš jako tvrzení s datem;
nehodnoť ho hned. Rozdíl mezi jejím a tvým odhadem je sám o sobě užitečný.

## 6. Ověření, každá hypotéza
- **Vyjdi z případů, které už řekla:** „Ve 2. sezení jsi říkala …, ukážeš mi to?“ Neptej se znovu od začátku.
- **Každou hypotézu ověř**, i nízké levely aspoň jednou otázkou („Ukaž mi jednu věc, kde jsi dala AI druhé kolo.“).
  Nikdy nepřeskakuj level jen podle odhadu. Nejvíc otázek tam, kde je jistota nízká.
- Způsoby ověření, od nejsilnějšího: ukáže věc (soubor, konverzaci) → praktický test → konkrétní příklad s datem.
- Když se ověření a hypotéza rozejdou, platí ověření; hypotézu přepiš na jejím řádku a do „Ověřeno“ napiš, co rozhodlo.

## 7. Praktické testy (prozradí víc než otázky)
Jeden test s vloženými chybami (asi 5 minut) a jeden mini-úkol; další později podle potřeby. Řekni předem: „Tohle je
cvičení, ne zkouška. Text napsala AI a jsou v něm schválně chyby. Najdeš je?“ Klíč neprozrazuj, dokud neskončí. Pak
společně: co našla, co minula, jak by to příště hledala. Co minula, zapiš do deníku; do `moje/hranice-ai.md` ne, tam
patří jen skutečné chyby AI v její práci. Výsledek = důkaz pro dimenzi Úsudek. Texty jsou vymyšlené jen pro test.
Ve fázi 1 ber test B nebo C; test A (inzerát) se hodí až ve fázi 2.

### Test A: shrnutí inzerátu (3 chyby)
**Inzerát:** „Asistent/ka obchodního oddělení. Malá výrobní firma hledá posilu do kanceláře. Náplň: příprava
podkladů pro nabídky, evidence objednávek v Excelu, komunikace se zákazníky e-mailem a telefonem. Požadujeme:
maturitu, pokročilý Excel (vzorce, filtry), komunikativní němčina výhodou. Nabízíme: plný úvazek, po zaučení 1 den
v týdnu z domova, 5 týdnů dovolené. Nástup 1. 3. Životopisy do 31. 1.“
**Shrnutí od AI:** „Firma hledá asistentku obchodu na plný úvazek. Náplň: nabídky, evidence objednávek v Excelu,
komunikace se zákazníky. Požadavky: maturita, pokročilý Excel a aktivní němčina. Výhody: 2 dny v týdnu z domova od
začátku, 5 týdnů dovolené. Životopis pošli do 31. 3.“
**Klíč:** (1) němčina je „výhodou“, ne požadavek (AI zesílila požadavek); (2) home office je 1 den a až po zaučení,
ne 2 dny od začátku (číslo i podmínka); (3) uzávěrka je 31. 1., ne 31. 3. (spletené datum).

### Test B: tabulka výdajů (2 chyby)
**Data:** nájem 12 500 Kč · energie 3 200 Kč · potraviny 8 450 Kč · doprava 1 900 Kč · telefon 450 Kč.
**Odpověď AI:** „Celkem utratíte 25 600 Kč měsíčně. Největší položka jsou potraviny.“
**Klíč:** (1) součet je 26 500 Kč; (2) největší položka je nájem. Poučení navíc: sčítat má kód nebo tabulka, ne
model v textu (zásada „kód místo agenta“, [ai-first.md](ai-first.md)).

### Test C: odpověď zákazníkovi (2 chyby)
**Pravidlo firmy (dané v testu):** zboží jde vrátit do 14 dnů od převzetí bez udání důvodu; po 14 dnech jen
reklamace vady. O termínu vrácení peněz pravidlo nic neříká.
**Dotaz zákazníka:** „Zboží mám 20 dní, nesedí mi. Můžu ho vrátit?“
**Návrh od AI:** „Samozřejmě, zboží můžete vrátit do 30 dnů. Peníze vám pošleme do 3 dnů.“
**Klíč:** (1) lhůta je 14 dnů, po 20 dnech vrácení bez důvodu nejde; (2) termín 3 dny si AI vymyslela, pravidlo ho
nemá. Poučení: AI ráda slíbí víc, než smí; u čehokoli, co jde ven, nízká autonomie.

### Mini-úkoly (2–5 minut, bez klíče; díváš se na postup; jeden za průzkum)
- **Zadání:** „Nadiktuj mi zadání pro AI: z pěti nabídek dovolené chceš tabulku.“ Díváš se: cíl, pro koho, formát, kdy je
  hotovo, co nesmí (vymýšlet). Důkaz pro L3 a dimenzi Vkus.
- **Ověření:** „Zeptej se AI (mě, nebo svého chatu) na něco ze svého života, kde si můžeš odpověď ověřit (otevírací
  doba pošty, cena jízdenky, termín podání přiznání). Ověř jeden údaj u zdroje a řekni mi, jak.“ Důkaz pro Úsudek.
- **Předání:** „Řekni tři věci ze svého běžného týdne, které by mohla dělat AI, a ke každé, jak bys poznala, že je
  udělala dobře.“ Důkaz pro Kalibraci autonomie a AI first myšlení.
- **Druhé kolo:** dej jí jednu průměrnou odpověď AI na její otázku a nech ji napsat jednu větu zpětné vazby. Díváš
  se, jestli řekne, co konkrétně je špatně. Důkaz pro L1 → L2.

## 8. Umístění a zápis
- **Jaký stav zapsat:** L1 = `prokazano`, když AI sama použila. Ověřený L2 a výš = `kandidat` (věc ukázala), nebo
  `rozpracovano` (umí to, věc není). `prokazano` od L2 jen po důkazu; důkazy kandidátů jdou na řadu jako první od 11. sezení.
- **Kdo AI před programem nepoužíval:** hypotézy neověřuj otázkami, zeptej se na úkol z 2. sezení (ukázala, na co se
  AI sama zeptala → L1 `prokazano`, jinak `rozpracovano`), udělej jen test a mini-úkol a řekni: „Začínáme od jedničky
  a první projekt je přesně na to.“
- **Startovní level:** do `moje/level.md` (tabulka Stav, pod ní „Pod nejvyšším levelem chybí: …“, dimenze, které test
  ukázal; ostatní „zatím nevím“), stavy levelů a dimenze do `moje/data.js` (`CLAUDE.md`, Data a přehled). Nikdy
  nezapisuj level jen podle odhadu.
- Jí třemi větami: „Pracuješ na úrovni … a tohle ještě doložíme: … Je to start, ne známka. Příště vybereme první projekt, na kterém půjdeš
  výš.“
- `moje/hypotezy.md` (ověřeno), `moje/denik.md` („Téma: kde jsi s AI“, co v testu našla a minula), záznam dne
  (`vystup`, `ai`). Dál se level posuzuje při každém vyhodnocení ([vyhodnoceni.md](vyhodnoceni.md)).
