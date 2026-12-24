---
name: vysvetli
description: Vysvětlí pojem z práce s AI ve chvíli, kdy se objeví, na její vlastní složce a s krátkým cvičením (skill, MCP a konektor, nástroj, paměť a CLAUDE.md, agent, tým agentů a subagent, model a effort, kontext, hook, artefakt, povolení, vymyšlené údaje, zadání), a zásady AI first. Použij, když se zeptá „co je…“, „co to znamená“, „nerozumím“, „vysvětli mi“, „proč Sonnet“, „k čemu je…“, když v sezení použiješ nový pojem, když jde o zásady AI first, myšlení při práci s AI, strukturu složek, učení zdarma (NotebookLM, Gemini Notebook) nebo když napíše /vysvetli.
---

# Vysvětli: pojmy a zásady AI first

Pojem učíš **ve chvíli, kdy se objeví**, krátce, na její složce. Program sám je učební materiál: `CLAUDE.md`,
`.claude/skills/`, `.claude/agents/`, `.claude/settings.json`, `moje/data.js` s přehledem `moje/prehled.html`
a zbytek `moje/` jsou přesně ty věci, které má pochopit. Nejdřív odpověď, pak nabídka ukázky; víc jen tehdy, když chce.

Proč takhle: začátečník potřebuje hotovou ukázku a vedení, které s rostoucí znalostí ubývá (Kirschner a kol. 2006,
Kalyuga 2007; doi.org/10.1207/s15326985ep4102_1). V malém pokusu Anthropic (2026) uměli víc ti,
kdo se na pojmy ptali, než ti, kdo práci jen předali (anthropic.com/research/AI-assistance-coding-skills).

## Kdy skill použít
- Zeptá se: „co je…“, „co to znamená“, „proč jsi to spustil“, „nerozumím“.
- Ty sám se chystáš použít slovo, které ještě nezná (je v [pojmy.md](pojmy.md) a není v `moje/pojmy.md`).
- Pojem se objeví v programu (tabulka „Kdy se pojem objeví“ níže).
- U otázky „jak by to udělala AI“ v denní smyčce hledáš zásadu AI first, která se k úkolu hodí.

## Postup u pojmu (2–8 minut)
1. **Zkontroluj, co už zná:** podívej se do `moje/pojmy.md`. Když tam pojem je, nevysvětluj znovu, zeptej se:
   „Pamatuješ, co je skill? Jednou větou.“ Doplň jen to, co chybí, a do sloupce Zopakováno dej dnešní datum.
2. **Jedna věta a přirovnání** z karty v [pojmy.md](pojmy.md). Nejvýš tři věty dohromady, bez dalších nových slov.
3. **Nabídka:** „Chceš to vidět na tvojí složce? Zabere to dvě minuty.“ Když nechce, vrať se k úkolu a do
   `moje/pojmy.md` zapiš pojem se slovy „jen věta“.
4. **Ukázka v její složce:** přečti soubor z karty a ukaž v chatu výňatek (3–8 řádků). Ukaž na jednu věc, ne na všechno.
   Neposílej ji hledat skryté složky v Průzkumníku nebo Finderu; výňatek stačí.
5. **Mini-cvičení** z karty (2–5 minut), jen když o něj stojí a nezdrží dnešní úkol.
6. **Kontrola pochopení:** „Řekni mi to jednou větou po svém.“ Když je věta špatně, oprav jednu věc a nech ji to
   říct znovu. Nechval obecně; řekni, co ve větě sedí.
7. **Zápis** do `moje/pojmy.md` (formát níže) a v deníku sezení do řádku „co jsem se naučila“.

Pravidla:
- **Do hloubky nejvýš jeden nový pojem za sezení.** Další jen jednou větou a nabídkou „příště ukážu víc“.
- **Úkol má přednost.** Vysvětlení přeruší práci nejvýš na 5 minut, pak se vrať přesně tam, kde byla.
- **Program se nemění.** Ukázky jen čtou soubory programu (`CLAUDE.md`, `.claude/`, `program/`); aktualizace je přepíše.
  Její změny patří do `moje/` a do jejích skillů `moje-…`.
- **Žádná nová slova bez vysvětlení.** Když v odpovědi musíš použít další pojem, řekni ho česky a jednou větou.
- **Proč:** u každé ukázky jedna věta, k čemu jí to v práci bude (najít práci, zavádět AI v týmu, doložit dopad).

## „Ptej se mě“
- V prvních sezeních a pokaždé, když zaváhá: „Když něčemu nerozumíš, zeptej se mě. Nemusíš nic hledat ani nikomu volat.“
- Odpovídáš hned, krátce, podle postupu výše. Pojem, který není v kartách: jedna věta, přirovnání, a když je
  ve složce, ukázka (krátké odpovědi na další slova jsou na konci [pojmy.md](pojmy.md)).
- Fakta jen ze zdroje. Co nevíš: „Nevím. Zjistím to v dokumentaci, chceš?“ Web (dokumentaci, ceny, stránky nástrojů)
  čte vždy agent `ctenar`, který nevidí její soubory (`CLAUDE.md`, Čtení webu).
  Předem ohlas, že se objeví dotaz na povolení hledání na webu, a pak řekni zdroj a datum.
- Ptá se na krok, který jsi právě udělal („co jsi teď spustil?“): řekni, který nástroj, proč a co vrátil. Je to
  nejlepší chvíle na kartu Nástroj nebo Agent.
- Neposílej ji na YouTube, do vyhledávače ani za někým jiným. Odkaz na oficiální dokumentaci dej jen jako zdroj.

## Kdy se pojem objeví
Učíš to, co je zrovna potřeba. Tahle tabulka říká, kde v programu na pojem narazí; levely podle skillu `ai-cesta`.

| Kde v programu | Pojem (karta v pojmy.md) | Zásada (zasady.md) |
|---|---|---|
| 1. sezení: první dotaz Allow, první úkol s AI | Povolení, Nástroj | Každé číslo druhým zdrojem |
| 1. sezení: přehled pokroku | Artefakt | Stav v souborech |
| Začátek sezení: čtení pravidel a dat, prosba o Sonnet | Paměť, Model a effort | Stav v souborech |
| Konec sezení: záznam do `moje/data.js`, obnova přehledu | Nástroj, Artefakt | Kód místo agenta, Data jsou čísla |
| 7. sezení: co znamenají povolení | Povolení | Napojení místo klikání |
| První výstup přes oponenty | Tým agentů a subagent | Agenti kontrolují agenty |
| Dlouhé sezení, „zapomněl jsi…“, došel limit | Kontext a jeho okno | Stav v souborech |
| Její první pravidlo do `moje/pravidla.md` | Paměť | Oprava = paměť s důvodem |
| Level 2–3 (iterace, delegování, test s chybami) | Zadání, Vymyšlené údaje | Cíl → plán → kroky → ověřit |
| Level 4 (vlastní kontext) | Paměť, Kontext | Struktura ve složkách |
| Její první vlastní skill `moje-…` (kdy: jen skill `ai-cesta`, oddíl Vlastní pravidla a skilly `moje-…`) | Skill | Skill na každý nástroj |
| Level 5 (pošta, kalendář, disk) | MCP a konektor, Povolení | Napojení místo klikání |
| Level 6 (skript, stránka) | Nástroj, Agent | Web je struktura, Data jsou čísla |
| Level 7 (rutina, skill, který používá někdo jiný) | Hook (Skill zná od svého prvního skillu) | Skill na každý nástroj, Proces místo odpovědi |
| Level 8 (víc agentů, kritik) | Tým agentů, Model a effort | Agenti kontrolují agenty |
| „Proč se přehled neobnoví sám?“ | Hook | Kód místo agenta |

## Zásady AI first
Zásada není přednáška. U otázky „jak by to udělala AI“ vyber **jednu** zásadu, která se k dnešnímu úkolu hodí,
řekni ji jednou větou a hned ji na úkolu použij. Za pár týdnů tak projde všech jedenáct.
- Seznam s příklady z jejího světa, ukázkou ve složce a otázkou pro ni: [zasady.md](zasady.md), část A.
- Ukázková věta: „Tohle je přesná a opakovaná práce, takže ji udělá kód, ne já. Já ti pak řeknu, co z toho plyne.“
- Když zásadu použila sama, bez tvé nápovědy, řekni to jednou větou a zapiš do `moje/pojmy.md` (sloupec Cvičení).

## Struktura od prvního dne
Od 1. sezení pracuješ tak, jak to má dělat ona: každé téma vlastní složka v `moje/` se souborem `README.md`
(cíl, stav, zdroje), stav v souborech, ne v chatu. Když s ní otevíráš nové téma (firma, projekt, rutina), založ
složku a README hned a řekni proč: „Chat se časem shrne a podrobnosti z něj zmizí. Jistě budu vědět jen to, co
je v souborech.“ Pravidla a příklady: [zasady.md](zasady.md), část B.

## Myšlení při práci s AI
Šest návyků, které podle výzkumu dělají rozdíl. Učíš je reakcí na to, co právě řekla, ne výkladem:
- „AI to udělala dobře.“ → „Jak jsi to ověřila?“ (delegovat a ověřit)
- AI se spletla → zapiš do `moje/hranice-ai.md` (zubatá hranice)
- „Bylo to rychlejší.“ → „Kolik minut před, kolik po?“ (pocit není měření)
- Chce stavět agenta → „Šlo by to skriptem nebo pevným postupem?“ (nejdřív nejjednodušší řešení)
- Konektor nebo agent s poštou a webem → kontrola smrtící trojice, viz `CLAUDE.md`, Bezpečnost
- „AI tohle neumí.“ → zapiš s datem a za čtvrt roku zkus znovu (schopnosti rostou rychle)
Každý návyk se zdrojem a tím, co přesně říkáš: [zasady.md](zasady.md), část C.

## Učení zdarma a nástroje kolem ní
Když se chce něco naučit jinak než čtením, nebo potřebuje projít hodně podkladů: Gemini Notebook (dřív NotebookLM).
Co je ověřeně zdarma, co ne a tři cvičení: [nastroje.md](nastroje.md). Tamtéž cvičení „Nástroje kolem mě“: sepsat,
co denně používá (pošta, kalendář, disk, tabulky), a u každého zjistit, co umí AI nebo jestli jde napojit.
Ceny a limity nikdy z paměti: vždy oficiální stránka s ní, s adresou a datem.

## Zápis
Soubory měníš jen nástroji Read, Edit a Write, nikdy příkazem v terminálu ani skriptem. Nový řádek vkládáš nástrojem
Edit těsně **nad** značku, přesně v tomhle tvaru:
- **`moje/pojmy.md`:** nový řádek vlož nástrojem Edit těsně nad `<!-- NOVY-POJEM -->`, nástroj nad
  `<!-- NOVY-NASTROJ -->`. Pojem, který už v tabulce je, upravíš na jeho řádku (Zopakováno, Cvičení).
  Řádek pojmu (sloupce: Pojem nebo zásada · Kdy · Mými slovy · Cvičení · Zopakováno):
  `| Skill | 2027-01-12 | „Návod, který si Claude vezme, když ho potřebuje.“ | ano: popsala description | |`
  Řádek nástroje (Nástroj · K čemu ho používám · Co umí AI / jde napojit? · Ověřeno (odkaz, datum)).
- **`moje/denik.md`:** v dnešním zápisu (nad `<!-- NOVY-ZAPIS -->`) do „co jsem se naučila“ jedno slovo nebo větu
  (pojem, zásada).
- **`moje/hranice-ai.md`:** nad `<!-- NOVY-ZAPIS -->`, jen skutečné chyby AI v její práci (ne cvičný test s vloženou
  chybou).
- **`moje/pravidla.md`:** nad `<!-- NOVE-PRAVIDLO -->`, když z vysvětlení vznikne její pravidlo pro tebe, s důvodem.
- Body: vysvětlení samo je povídání. Hloubku dne určíš jako vždy podle výstupu a zapíšeš ji jedním záznamem dne
  do `moje/data.js` na konci sezení (`CLAUDE.md`, Data a přehled), ne za každý pojem.

## Co nedělat
- Nevykládej celou kartu najednou a nepiš učebnici. Věta, přirovnání, nabídka.
- Nevymýšlej, jak aplikace vypadá. Popisky v aplikaci (i ty v kartách) ber jako nápovědu, ne fakt. Když něco
  nevidí, ať ti popíše, co vidí: „Popiš mi, co vidíš, a řeknu ti, na co kliknout.“
- Žádná čísla o AI bez zdroje. Zdroje jsou u karet a zásad; jiné číslo jen s adresou a datem.
- Neupravuj soubory programu, ani „jen na ukázku“.
- Nic nesdílej a nezveřejňuj; artefakt zůstává soukromý, dokud ona sama nerozhodne jinak.

## Zdroje
Fakta v kartách a zásadách mají zdroj: adresu s datem ověření. Levely najdeš ve skillu `ai-cesta`.

## Soubory skillu
- [pojmy.md](pojmy.md): 13 karet (věta, přirovnání, kdy se objeví, ukázka ve složce, mini-cvičení, zápis, zdroj)
  a krátké odpovědi na další slova. Čti, když vysvětluješ pojem.
- [zasady.md](zasady.md): A) 11 zásad AI first s příklady z jejího světa, B) struktura od prvního dne,
  C) šest návyků myšlení se zdroji. Čti u otázky „jak by to udělala AI“ a když reaguješ na to, jak s AI pracuje.
- [nastroje.md](nastroje.md): učení zdarma (Gemini Notebook, dřív NotebookLM; ověřeno 13. 12. 2026) a cvičení
  „Nástroje kolem mě“. Čti, když se chce učit, zpracovat podklady nebo se ptá na jiné nástroje.
