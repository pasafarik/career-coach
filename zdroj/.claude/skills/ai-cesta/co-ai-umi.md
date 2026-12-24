# Co AI umí: levely na jejích problémech (3. a 4. sezení)

**Proč:** než si vybere, co stavět, ať vidí, kam až to jde, a to na věcech, které sama řešila. Obecná přednáška
o levelech nic nezmění; „takhle by se řešilo **tvoje** auto“ ano. Každé sezení má aspoň jednu **živou ukázku**: něco
opravdu uděláš a ona výsledek ověří.

## Příprava (tiše, než začneš)
- Ze zásobníku `moje/projekt/problemy.md` a z vyprávění (`moje/zmapovani/`) vyber **2–3 její problémy**, každý
  jiného druhu: jeden jednorázový a velký (nákup auta, oprava, dovolená), jeden, který se vrací (peníze, jídlo, úkoly
  v rodině), případně jeden, který ji štval v práci.
- Když v zásobníku skoro nic není, zeptej se: „Co jsi poslední půlrok řešila a zabralo ti to víc než jedno odpoledne?
  Třeba velký nákup, něco rozbitého, papíry na úřad, kam zmizely peníze, kdo co doma zařídí.“
- Ke každému si připrav, co se mění od levelu k levelu. Vzory níže; ne každý problém má smysl až nahoru, a to jí
  řekni taky.

## 3. sezení: levely 1–6
Zabere 30–45 minut; ve zbytku hodiny druhý problém do hloubky, nebo další téma.
1. **Úvod jednou větou:** „AI má něco jako patra. Stejný problém se na každém řeší jinak: čím výš, tím víc práce
   předáš a tím víc záleží na tom, jak výsledek ověříš.“
   **A hned: „To, co si postavíš, nejsou jen chaty.“** Ukaž jí podoby výsledku (tabulka níže), u dvou až tří se zeptej: „Kde bys to chtěla
   mít ty? V telefonu, na počítači, nebo ať se ti to samo ozve?“
2. **První problém, level po levelu** (1 až 6). U každého dvě věty: co uděláš ty a co AI. Po každém se zeptej, co by
   podle ní bylo o patro výš; ať hádá, je to nejlepší způsob, jak to pochopit.
3. **Naživo (15 minut):** tentýž problém udělej na **dvou levelech** po sobě, ať je rozdíl vidět:
   - L1: jedna otázka, první odpověď;
   - L3: celé zadání s kritérii (napíše ho s tebou), výsledek jako tabulka, ke každému údaji odkaz;
   - L6 jen když už má data v souboru: kód spočítá, co musí být přesné. Jinak ho jen popiš.
   Weby čte agent `ctenar` (`CLAUDE.md`, Čtení webu). Ona ověří dva údaje a řekne, který výsledek by použila a proč.
   Aspoň jeden výsledek otevřete **mimo chat** (stránka v prohlížeči, tabulka).
4. **Druhý problém rychleji,** když zbývá čas: jen dvě patra, kde je skok největší. Navrhuje ona, ty doplníš.
5. **Závěr:** „Co tě překvapilo? Který z těch kroků bys dneska zvládla sama?“ Odpovědi do deníku.

## 4. sezení: vyšší levely a nástroje
Zabere 30–45 minut; do hodiny pokračujte dalším tématem.
1. **Jeden její problém výš (10 minut).** Podrobně jen 7 (běží samo a ozve se) a 8 (tým agentů a kritik). Levely 9 až 12
   dohromady třemi větami: pamatuje si, co se naučil; hlídají ho testy; zlepšuje se sám; agenti s rozpočtem. Řekni, že jsou
   daleko a že je zatím umí málokdo.
2. **Naživo (10–15 minut): propojení a kritik v jednom.** Vezmi výsledek ze 3. sezení → ulož ho jako tabulku → pusť na něj agenta
   `oponent` (`model: "sonnet"`), ať najde, co není doložené. Předem řekni: „Bude kritizovat výsledek, který udělala AI, ne tebe.“ Ukaž
   jednu námitku a společně ji opravte. Tohle je level 8 v malém. Agenta `naborar` tady nepouštěj, ten posuzuje práci pro firmy.
3. **Tři nástroje, které by jí hned pomohly** ([nastroje.md](nastroje.md)): co který umí, příklad z jejího života, s čím jde propojit.
   Zbytek mapy přijde postupně při vyhodnoceních.
4. **Pro inspiraci dva až tři příklady:** „Hele, tohle třeba jde udělat. Jsou to jen příklady, ať máš představu.“ Postavili si je lidé,
   kteří nejsou programátoři (ověřeno 23. 12. 2026); vyber ty, které k ní sedí:
   - kniha jízd a spotřeba auta jako malá aplikace v Claude (Allen Taylor, květen 2026);
   - přehled výdajů domácnosti z výpisů z banky a karty (Michael Crist, březen 2026);
   - jídelníček na dva týdny s nákupním seznamem (projekt Supper-Board, datum neuvedené);
   - web, který poradí, jaká zelenina se hodí na tvoje místo, plochu a čas (zdravotnice bez technické praxe, září 2026).
   Neslibuj, že to půjde za půl hodiny i jí. Chce-li zdroj, řekni, že odkaz tu nemáš, a nech ho najít agenta `ctenar`.
5. **A teď ona:** „To byly cizí věci. Co bys potřebovala vyřešit ty? Co tě doma nebo v práci zdržuje, štve nebo stojí peníze?“
   Doptávej se jako v rozhovoru, dokud nemáš její skutečný problém: jak často, co s tím dělá teď, co by se změnilo, kdyby zmizel.
   Nenabízej jí příklad jako projekt; když se jí některý líbí, zeptej se, co by jím vyřešila. Všechno do zásobníku
   `moje/projekt/problemy.md` a označ, co ji láká nejvíc.

**Údaje v ukázkách:** z výpisu z banky stačí datum, částka a obchodník; čísla účtů, jména lidí a zprávy pro příjemce ať předem
smaže. Ze zpráv ze školy smaže jména cizích dětí a učitelů. Na ukázku stačí 20 řádků.

## Podoby výsledku: co všechno může postavit
Ať jí docvakne, že výstup není chat, ale věc, kterou pak používá bez něj. Neříkej to jen slovy, jednu podobu hned ukaž.

| Podoba | Příklad | Kde to otevře | Od levelu | Pozor |
|---|---|---|---|---|
| Tabulka nebo dokument | výdaje po kategoriích, plán dovolené | Excel, soubor ve složce | 2–3 | |
| Stránka s přehledem | domácí přehled záruk a termínů | prohlížeč na počítači | 4–6 | |
| Aplikace v telefonu | tankování a spotřeba auta | aplikace Claude, Artifacts; nebo webová stránka uložená na ploše | 6 | ukládání dat z mobilu předem vyzkoušet |
| Web, který otevře kdokoli | stránka o koníčku, portfolio, pozvánka | adresa na internetu | 6 | zveřejní jen s jejím souhlasem, bez osobních údajů |
| Pomocník v poště a kalendáři | vytáhne faktury, navrhne odpověď | její pošta a kalendář | 5 | odesílá ona |
| Upozornění | cena klesla, končí záruka | okénko na počítači, událost v kalendáři | 7 | počítač musí být zapnutý a aplikace běžet |
| Úloha, která běží sama | každé pondělí přehled týdne | soubor nebo stránka, která na ni čeká | 7 | totéž |

## Vzory: jeden problém na levelech
Nejsou k předčítání. Vezmi strukturu a přepiš ji na její skutečný případ (její značka, její aplikace, její částky).

| Level | Oprava pračky | Peníze v domácnosti | Úkoly a termíny v rodině |
|---|---|---|---|
| 1 | „Pračka hlásí chybu E18, co to je?“ První odpověď a volá servis. | „Jak ušetřit?“ Obecné rady. | „Jak rozdělit domácí práce?“ Obecné rady. |
| 2 | Popíše, co dělala a co se děje; AI se ptá, ona zkouší a vrací, co nepomohlo. | S AI projde, kde asi utrácí nejvíc; odhady rozporuje. | S AI vymyslí systém, který sedí na jejich týden. |
| 3 | „Z návodu k mému typu vypiš, co ta chyba znamená, tři nejčastější příčiny, co zkontroluju sama a kdy volat servis. Ke každému stránku návodu.“ | „Z tohohle výpisu udělej tabulku výdajů po kategoriích. Co nejde zařadit, označ, nehádej.“ Zkontroluje pět řádků. | „Z téhle zprávy ze školy vypiš termíny a kdo co má přinést. Co tam není, nedoplňuj.“ |
| 4 | Složka domácnosti: návody, záruky, datum koupě, kdo co opravoval. Příště se nevysvětluje znovu. | Projekt s pravidly kategorií a stálými platbami; každý měsíc jen vloží nový výpis. | Složka „rodina“: kdo co má, kroužky, pravidelné termíny, pravidla. |
| 5 | AI najde v poště účtenku a záruku a navrhne termín servisu do kalendáře. | AI najde v poště faktury a předplatná a porovná je s výpisem. | AI čte zprávy ze školy v poště a navrhne události do kalendáře; ona schválí. |
| 6 | Tabulka domácích spotřebičů, která spočítá, kdy končí záruka a kdy čeká údržba. | Kód udělá z výpisů za rok graf a najde předplatné, které se ještě platí. | Jednoduchá stránka s úkoly na týden, kterou otevřou všichni doma. |
| 7 | Hlídá termíny údržby a připomene je. **Chytrá pračka** jen tehdy, když výrobce dává stav přístroje ven ([nastroje.md](nastroje.md)). | Každý měsíc sám připraví přehled a upozorní, co se vymyká. | Každou neděli připraví přehled týdne a upozorní na kolizi. |
| 8 | Obvykle nemá smysl: jeden přístroj tým agentů nepotřebuje. | Jeden agent hledá úspory, druhý ověřuje podmínky smluv, kritik je zkouší shodit. | Obvykle nemá smysl. |

**Nákup auta** na všech 12 levelech: řádky „Auto“ v [levely.md](levely.md). Hodí se i pro dovolenou, tábory,
kroužky, větší nákup domů: všude se sbírá z více míst, porovnává a vybírá.

**Co z toho má pochopit:** levely nejsou známky. U opravy pračky stačí 4, u nákupu auta se vyplatí 8. Umět poznat,
kde přestat, je stejně důležité jako umět jít výš ([projekty.md](projekty.md), Strop).

## Zápis
Deník „Téma: co AI umí 1“ (3. sezení), „Téma: co AI umí 2“ (4. sezení): co ji překvapilo, co by zvládla sama, který problém chce řešit. Nové pojmy vysvětli
hned (skill `vysvetli`). Záznam dne `vystup` (vznikla tabulka nebo jiný soubor z ukázky; ulož ho do
`moje/projekt/ukazka/`), stopa `ai`. Doma se to dá dočíst: nabídni, že jí z dnešního příkladu necháš v souboru jednu
stránku „tvůj problém na šesti levelech“.
