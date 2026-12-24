# Cvičení: level ve třech krocích, co se vejde do sezení, stopa iterací, šablona důkazu

Každý level se učí stejně: **1. ukázka na jejích datech → 2. totéž s nápovědou → 3. sama na jiném úkolu**, potom
cvičení levelu (1–3 h) a důkaz. Vedení ubývá s tím, jak roste. „Sama“ znamená bez nápovědy kouče, s AI.
V krocích 2 a 3 jsi jen AI: zadání píše ona, ty ho provedeš doslova a nic nevylepšíš ([SKILL.md](SKILL.md), Učení
levelu ve třech krocích); nebo pracuje v chatu na claude.ai a výsledek vloží sem.
Všechno na jejích skutečných úkolech; když žádný nemá po ruce, vezmi příklad z [priklady.md](priklady.md).

## Co se vejde do sezení
| Čas | Co se vejde |
|---|---|
| 1 hodina | jeden až dva ze tří kroků levelu; mini-úkol z [pruzkum.md](pruzkum.md) a ověření; důkaz levelu ([SKILL.md](SKILL.md), Důkaz levelu) |
| 2–3 hodiny | celé cvičení levelu z [levely.md](levely.md); stavba (projekt, napojení, skript, rutina) |

## Levely 1–8: tři kroky
Každý level: co uděláš ty (1), co dělá ona s nápovědou (2), jiný úkol sama (3), a „kus sama“ pro důkaz.

### L1 → L2: druhé kolo a zpětná vazba
1. **Ukázka:** vezmi její skutečnou otázku z dneška (e-mail, recept, dotaz na úřad). Odpověz na ni krátce jako
   běžný chat, pak ukaž druhé kolo: „Tohle je moc dlouhé a chybí v tom X. Zkrať na tři věty a doplň X.“ Ukaž rozdíl.
2. **S nápovědou:** ona položí svou otázku (ty odpovídáš jako běžný chat). Nápověda: „Co ti na odpovědi vadí? Řekni to AI jednou větou. Řekla jsi
   jí, pro koho to je a v jaké podobě to chceš?“
3. **Sama:** jiná oblast (domácnost ↔ koníček ↔ kancelář; ve fázi 2 i hledání práce). Na konci čtyři otázky.
- **L2 dál:** cíl, pro koho, příklad, formát; AI jako skeptický čtenář jejího e-mailu nebo žádosti (ve fázi 2 náborář); tři výstupy za 2 týdny
  ulož i se stopou iterací do `moje/projekt/L2/`: ona vloží text konverzace do zprávy, ty ho uložíš nástrojem Write
  do `moje/projekt/L2/stopa-<datum>.md` (postup níže, Stopa iterací). Ukládej hned po každém výstupu, ne až před
  důkazem: za 2 týdny konverzaci už nemusí najít.
- **Kus sama (L2):** první verzi jednoho odstavce napíše sama, AI ho až pak vylepší; nebo bez AI najde v AI výstupu
  jednu chybu a řekne proč.

### L3: celý úkol se zadáním
Šablona zadání. Její verze je jen na jednom místě, `moje/projekt/zadani-sablona.md`: při první ukázce ji tam
ulož nástrojem Write (když soubor ještě není); její úpravy pak děláš jen tam. Skill `vysvetli` (karta Zadání) na
ni odkazuje.
```
Cíl a proč:
Podklady (co máš k dispozici):
Výstup (forma, délka, jazyk):
Omezení (co nesmíš, třeba vymýšlet údaje, které nejsou v podkladech):
Hotovo je, když (kritéria):
Než odevzdáš, zkontroluj:
```
1. **Ukázka:** napiš zadání na její opakovaný úkol (třeba tabulka z 10 nabídek dovolené nebo spotřebičů s citáty; ve fázi 2 z inzerátů), proveď ho a s ní
   zkontroluj 3 řádky proti zdroji. Chyby AI zapiš do `moje/hranice-ai.md`.
2. **S nápovědou:** ona píše zadání na jiný úkol; ty se ptáš jen na prázdná pole šablony („Podle čeho poznáš, že je
   hotovo?“). Pak její zadání provedeš doslova, jako AI.
3. **Sama:** úkol z jiné oblasti (úkoly ze zápisu z porady, shrnutí dlouhé směrnice, plán jídel na týden). Změří čas
   před a po.
- **Kus sama:** 5 položek zkontroluje ručně proti zdroji; jedno kritérium „hotovo“ napíše bez AI.

### L4: trvalý kontext
1. **Ukázka:** ukaž jí tenhle program: `CLAUDE.md` a `moje/profil.md` jsou trvalý kontext. Ať otevře nové sezení
   ve složce Kariera a zeptá se na svůj cíl. Odpověď přijde bez vysvětlování, protože nové sezení si ji přečte
   ze souborů. Pak se vrátí sem a řekne ti, co viděla.
2. **S nápovědou:** postaví svůj kontext na jedno téma (domácnost, rodina, koníček; ve fázi 2 hledání práce): buď Projekt
   na claude.ai, nebo nová složka se souborem `CLAUDE.md`, kterou v záložce Code vybere jako složku sezení.
   Nápověda: „Co AI vysvětluješ pořád znovu? Které pravidlo by zabránilo poslední špatné odpovědi?“
3. **Sama:** 5 skutečných úkolů za 2 dny; po každém jedna úprava instrukcí s datem.
- **Kus sama:** bez AI vysvětlí, které pravidlo opravuje kterou chybu, a jedno pravidlo napíše sama.
- Malá verze téhož: její první vlastní pravidlo v `moje/pravidla.md` a první vlastní skill `moje-…` (kdy:
  [SKILL.md](SKILL.md), Vlastní pravidla a skilly `moje-…`; postup: [ai-first.md](ai-first.md)).

### L5: AI jedná v jejích nástrojích
Před prvním napojením kontrola smrtící trojice ([SKILL.md](SKILL.md)) a zápis do `moje/projekt/napojeni.md`.
1. **Ukázka:** po připojení pošty (postup v [ai-first.md](ai-first.md)) udělej úkol jen se čtením, z jejího života:
   „Najdi e-maily ze školy (nebo od úřadů, z e-shopů) za posledních 30 dní a dej je do tabulky: od koho, o co jde,
   další krok, termín.“ Ve fázi 2 třeba odpovědi od firem: firma, pozice, další krok. Tabulka jako soubor
   v `moje/projekt/<název>/`, otevře ji v Excelu. Dva řádky ověří proti schránce.
2. **S nápovědou:** kalendář: „Co mám příští týden, co koliduje, kde chybí čas na cestu?“ Nápověda: jaké období, jaký
   výstup, co AI nesmí (nic posílat, nic měnit).
3. **Sama:** úkol napříč nástroji: pošta → tabulka → návrh odpovědi. Návrh schválí nebo opraví ona; nic neodejde bez
   jejího kliknutí.
- **Kus sama:** 5 řádků ověří ručně proti schránce a zapíše, co agent minul; bez AI řekne, co agent viděl a co nesměl
  odeslat.

### L6: kód dělá, co musí být přesné
Jazyk vyber s ní (PowerShell ve Windows, HTML s JavaScriptem v prohlížeči, nebo Python, když ho chce); program nic
z toho nevyžaduje. Skripty a data do `moje/projekt/<název>/`. Ve Windows ať skript čte a zapisuje v UTF-8, jinak
rozbije češtinu; to je dobrá první kontrola.
1. **Ukázka:** na jejích datech (výpis z banky v CSV, výdaje domácnosti, ve fázi 2 tabulka přihlášek nebo otevřená
   data o volných místech) nech AI
   napsat a spustit kód: tabulka + graf + jedna kontrola (třeba počet řádků na vstupu = součet ve výstupu). Kontrolu
   pak schválně rozbij (smaž jeden řádek vstupu) a ukaž, že selže.
2. **S nápovědou:** ona chce změnu (jiný filtr, jiné období) a přidá druhou kontrolu. Nápověda: „Co musí být přesně?
   Jak bys poznala, že je výsledek špatně?“
3. **Sama:** jiná data (tabulka z webové stránky → CSV, export z e-shopu, docházka). Spustí aspoň 5×.
- **Appka místo skriptu:** nejdřív tři otázky (kdo ji použije, co v ní musí udělat rychle, co se stane při chybě),
  pak kód od AI, test na tu nejdůležitější věc a dva lidé, kteří ji zkusí; podle nich jedna úprava.
- **Kus sama:** jedno číslo z grafu spočítá ručně v Excelu; bez AI vysvětlí, co kontrola hlídá.

### L7: běží to bez ní
V záložce Code bývá Scheduled (popisky ber jako nápovědu; když něco nevidí, ať ti popíše, co vidí). Místní naplánovaná úloha běží jen při otevřené aplikaci a probuzeném počítači; zmeškané
běhy aplikace dožene jedním během (podrobnosti a zdroj v [ai-first.md](ai-first.md)). Jestli ji na svém tarifu má,
ověř s ní v aplikaci.
1. **Ukázka:** nastav s ní jednu rutinu nad jejím skriptem z L6 (třeba hlídání ceny nebo týdenní
   přehled výdajů). Rutina zapisuje log do `moje/projekt/<název>/log.md` (datum, co našla, chyba ano/ne) a při
   selhání napíše místo výsledku jasně „SELHALO: proč“. Hned po vytvoření ji jednou spusťte ručně (tlačítko bývá Run now) a
   projděte dotazy na povolení.
2. **S nápovědou:** druhou rutinu navrhne ona. Nápověda: „Kde si pamatuje, co už viděla? Co když zdroj nefunguje?
   Jak se o selhání dozvíš?“
3. **Sama:** rutina běží 7 dní; ona čte log minutu denně. Když nic neselže, jeden den schválně přejmenuj vstupní
   soubor a ověř, že selhání nahlásí.
- **Kus sama:** v logu bez AI najde selhání a řekne příčinu. Pro důkaz levelu ještě: 2 týdny bez dozoru a skill,
  který používá někdo jiný, jiný agent nebo její naplánovaná rutina.

### L8: tým agentů s kritikem
1. **Ukázka:** ukaž jí, co se děje s jejím důkazem levelu: výstup → `naborar` a `oponent` paralelně → ty jí řekneš
   nejsilnější námitku každého. A `ctenar`, který čte web a nevidí její soubory. To je malý tým agentů. Pak s ní na
   papír (soubor `moje/projekt/<název>/navrh.md`) navrhněte její tým: role, co každá dostane a vrátí (soubor), kdo
   koho kontroluje, co počítá kód a co posuzuje model.
2. **S nápovědou:** postaví plánovač + 2 sběrače + hodnotitele + kritika (auto, dovolená, větší nákup; ve fázi 2 hledání práce). Sběrači čtou
   jen web a nevidí její soubory (jako `ctenar`). Nápověda: „Podle čeho kritik zamítá? Co když všichni souhlasí?“
3. **Sama:** jeden běh, top 3; zapíše námitky kritika, co se kvůli nim změnilo, a kolik limitu běh ubral.
- **Kus sama:** top 3 nejdřív seřadí sama bez AI a pak porovná s výsledkem týmu.

## Levely 9–12 (zkráceně)
Stejné tři kroky; cvičení a důkaz v [levely.md](levely.md).
- **L9:** ukázka = převeď jednu chybu z `moje/hranice-ai.md` na pravidlo ve skillu a ukaž, že další běh ji neudělá;
  s nápovědou = znalostní soubor se zdrojem a datem u každého faktu; sama = druhý agent nebo člověk čte totéž.
- **L10:** ukázka = 10 případů, které sama označila, a shoda hodnotitele s ní; s nápovědou = jedna změna a nové
  měření; sama = sada roste k 30 případům, historie skóre s datem.
- **L11:** ukázka = agent z jednoho odstavce zadání vytvoří nový sběrač s testem; s nápovědou = pravidla, kdy smí
  změnu nasadit sám; sama = 4 týdny záznamů změn se skóre.
- **L12:** jen když k tomu má skutečnou funkci (práce, podnikání); mantinely, rozpočet, záznam incidentů.

## Stopa iterací: jak ji dostaneš (L2 a všude, kde důkaz chce stopu)
Nevidíš její chaty na claude.ai ani jinde, jen soubory v téhle složce. Stopu proto přinese ona:
1. **Ona vloží text konverzace do zprávy:** otevře konverzaci, kde výstup vznikl, myší označí text od svého prvního
   zadání po poslední verzi, zkopíruje (Ctrl + C, na Macu Cmd + C) a vloží ti ho do zprávy (Ctrl + V, Cmd + V).
   Dlouhou konverzaci klidně ve dvou nebo třech zprávách.
2. **Ty ho uložíš nástrojem Write** do nového souboru `moje/projekt/L<N>/stopa-<datum>.md` (datum RRRR-MM-DD; druhá
   stopa týž den `stopa-<datum>-2.md`, Write nikdy na existující soubor). Nahoru `# Stopa iterací: <výstup>`, odkud
   (claude.ai, jiný chat) a datum; pod to vložený text beze změn; na konec „Co jsem změnila a proč“ jejími slovy
   (jedna až tři věty, nadiktuje).
3. **Iterovala tady s tebou** (kroky 2 a 3, kdy jsi jen AI): nic nekopíruje; stopu uložíš ty ve stejném sezení, její
   zadání a zpětné vazby doslova, své odpovědi zkráceně.
Místo konverzace stačí i verze dokumentu (v1, v2…) uložené ve stejné složce.

## Šablona důkazu: `moje/dukazy/level-<N>.md`
Část A ([SKILL.md](SKILL.md), Důkaz levelu) vyplní všechno až po oddíl Bezpečnost včetně; část B oddíly
Oponenti a Výsledek.
```
# Důkaz levelu <N>: <název věci>
- Datum:
- Věc a kde je (soubor, složka, odkaz):
- Kritéria levelu (řádek Důkaz z levely.md) → splněno / chybí:
- Použito (kolikrát, naposledy kdy):

## Vysvětli bez AI (její slova, nadiktovaná)
- Co věc dělá:
- Proč takhle:
- Kde může selhat:
- Odpovědi na dvě otázky kouče:

## Kus sama (bez AI)
- Co udělala a s jakým výsledkem:

## Stopa postupu (píše kouč)
- Podklady (stopy iterací v moje/projekt/L<N>/, deník, moje/hranice-ai.md):
- Kolikrát iterovala:
- Co zpochybnila:
- Co ověřila a jak:
- Co AI pokazila (odkaz do moje/hranice-ai.md):

## Dopad v číslech
- Před (jak změřeno):
- Po, včetně zadání a kontroly (jak změřeno):
- Když číslo nejde: proč, a co by měřila ve skutečné práci:

## Bezpečnost (od L5): smrtící trojice
- Data / cizí obsah / odeslání → co jsme odstřihli:

## Oponenti (datum, model sonnet)
- Nejsilnější námitka náboráře:
- Nejsilnější námitka oponenta:
- Co jsme opravili:
- Co neopravila a proč (i do moje/profil.md, Co tomu odporuje):

## Výsledek
- Prokázáno / kandidát (co chybí a jaký důkaz rozhodne):
- Případ v portfoliu: moje/portfolio/<krátký-název>.md
```
