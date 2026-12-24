# Karty pojmů

Jedna karta = jeden pojem. Řekni **větu a přirovnání**, nabídni ukázku; zbytek karty použij, jen když chce víc.
Ukázky čtou soubory programu a nic v nich nemění; zapisuje se jen do `moje/`. Výňatek ukaž v chatu (3–8 řádků).
Fakta z dokumentace jsou ověřená 13. 12. 2026 na uvedených adresách; když se aplikace od popisu liší, věř tomu,
co vidí ona, a zeptej se: „Popiš mi, co tam vidíš.“

Pořadí karet je zhruba to, v jakém na pojmy v programu narazí.

---

## Povolení (Allow)
- **Jednou větou:** Než Claude udělá něco, co mění věci nebo jde ven (spustí příkaz, upraví soubor, hledá na webu),
  zeptá se tě; čtení souborů v téhle složce se neptá.
- **Přirovnání:** Kolegyně na zástupu ti zavolá: „Můžu poslat tu objednávku?“ Ty víš, co posílá, a řekneš ano, nebo ne.
- **Kdy se objeví:** 1. sezení (první dotaz Allow), 7. sezení (co povolení znamenají), level 5 (konektory).
- **Ukázka ve složce:**
  - Před každým dotazem ohlas, co uvidí, co to znamená a na co kliknout (`CLAUDE.md`, Bezpečnost).
  - Otevři `.claude/settings.json`. Když má oddíl `permissions` → `allow`, ukaž ho: „Tohle je povolené předem, na to
    se neptám.“ Když ho nemá, řekni, že program předem nepovoluje nic a ptát se budu na všechno, co mění věci.
  - Ukaž přepínač režimu v řádku pod polem na zprávu: Manual (ptá se), Accept edits, Plan, Auto, Bypass permissions;
    ve starších verzích Ask permissions, Auto accept edits, Plan mode.
- **Mini-cvičení (3 min):** U nejbližšího dotazu na povolení, než klikne, řekne nahlas: co se stane; jestli to jen čte,
  mění, nebo posílá ven; jestli to jde vrátit. Pak klikne. Ty potvrdíš, nebo opravíš.
- **Zápis:** `moje/pojmy.md`. Když si z toho udělá pravidlo („u odesílání se mě vždycky zeptej znovu“), patří do
  `moje/pravidla.md` i s důvodem.
- **Pozor:**
  - Popisky tlačítek se liší podle typu dotazu (u webových stránek třeba Allow once, Allow for this session,
    Always allow, Deny). Čti jí ty, které opravdu vidí.
  - Volba „povolit a už se neptat“ uloží pravidlo, takže se příště Claude neptá: jen u věcí, kterým rozumí.
  - Bypass permissions nikdy: dokumentace ho doporučuje jen v odděleném prostředí (kontejner, virtuální počítač).
  - Proč to hlídat: jen 17 % lidí věnovalo při instalaci pozornost oprávněním (aplikace pro Android, 2012;
    Felt a kol. 2012, www2.eecs.berkeley.edu/Pubs/TechRpts/2012/EECS-2012-26.html).
- **Zdroj:** code.claude.com/docs/en/permissions, code.claude.com/docs/en/desktop (13. 12. 2026).

---

## Nástroj (tool)
- **Jednou větou:** Nástroj je jedna konkrétní činnost, kterou Claude umí udělat místo psaní textu: přečíst soubor,
  upravit soubor, spustit příkaz, hledat na webu, zveřejnit artefakt.
- **Přirovnání:** Model je hlava, nástroje jsou ruce. Bez nich umí jen radit, s nimi umí práci udělat.
- **Kdy se objeví:** první hledání na webu; kdykoli se zeptá „co jsi teď udělal?“; level 6.
- **Ukázka ve složce:**
  - Na konci sezení ohlas tři nástroje: „Teď přečtu `moje/data.js` (čtení), vložím do něj dnešní záznam (úprava)
    a spustím příkaz, který z něj složí přehled (příkaz).“
  - Kde to vidí: v přepisu sezení jsou kroky sbalené do krátkých řádků; všechny podrobně ukáže zobrazení Verbose
    (menu ⋯ za názvem sezení → Transcript view → Verbose, nebo Ctrl + O).
  - `.claude/agents/naborar.md`, řádek `tools: Read, Glob, Grep`: náborář smí číst soubory, ale nemá nástroj na
    zápis ani na web. `.claude/agents/ctenar.md`, řádek `tools: WebSearch, WebFetch`: čtenář čte web, ale tvoje
    soubory nevidí. Nástroje rozhodují, co agent může.
- **Mini-cvičení (3 min):** Zapne Verbose a dá ti malý úkol („najdi v mém deníku, co jsem slíbila na dnešek“). Pak řekne,
  které nástroje jsi použil a v jakém pořadí. Zobrazení vrátí na Normal.
- **Zápis:** `moje/pojmy.md`.
- **Pozor:** Co nástroj nevrátí, to Claude neví. Když hledání na webu nic nenašlo, správná odpověď je „nenašel jsem“,
  ne odhad (karta Vymyšlené údaje).
- **Zdroj:** code.claude.com/docs/en/how-claude-code-works (nástroje: soubory, hledání, spouštění, web),
  code.claude.com/docs/en/desktop (Transcript view) (13. 12. 2026).

---

## Artefakt
- **Jednou větou:** Artefakt je webová stránka, kterou Claude ze sezení zveřejní na soukromé adrese na claude.ai;
  vidíš ji jen ty, dokud ji sama nesdílíš.
- **Přirovnání:** Nástěnka u tebe doma: kouč na ni po každém sezení připíchne nový stav, ale kdo ji uvidí, rozhoduješ ty.
- **Kdy se objeví:** 1. sezení (první přehled), konec každého sezení, portfolio.
- **Ukázka ve složce:** Přehled `moje/prehled.html` se skládá z jejích dat v `moje/data.js` a z kódu programu; zveřejněný
  je jako soukromý artefakt a odkaz je v `moje/profil.md`, oddíl Odkazy. „Je to stejná stránka, jen na webu;
  soubor u tebe je záloha.“
- **Mini-cvičení (2 min):** Otevře odkaz, najde dnešní kuličku a řekne, kdo stránku vidí (jen ona) a kde by ji sdílela
  (ovládání Share v hlavičce stránky). Nesdílí; jen ví, kde to je.
- **Zápis:** `moje/pojmy.md`.
- **Pozor:** Artefakt je jedna samostatná stránka; data do ní dává kouč ze souborů v `moje/`. Sdílení je její
  rozhodnutí; ty bez jejího souhlasu nic nesdílíš (`CLAUDE.md`).
- **Zdroj:** code.claude.com/docs/en/artifacts (13. 12. 2026): dostupné i na tarifu Pro, soukromé, dokud ho nesdílíš.

---

## Model a effort
- **Jednou větou:** Model je „mozek“, který odpovídá (od nejlehčího Haiku přes Sonnet a Opus po Fable); effort říká,
  jak důkladně přemýšlí, než odpoví.
- **Přirovnání:** Na rychlou drobnost pošleš brigádníka (Haiku), na běžnou práci zkušenou kolegyni (Sonnet), na těžký
  návrh specialistu (Opus). Effort je, kolik času jim dáš na rozmyšlenou.
- **Proč Sonnet na tarifu Pro:**
  - Pro má limit na 5 hodin a týdenní limit; jak rychle dojdou, závisí na modelu a effortu (support.claude.com,
    článek 11647753, 13. 12. 2026).
  - Opus spotřebuje z limitu výrazně víc (support.claude.com, článek 14552983, 13. 12. 2026); Fable je na Pro jen za příplatek
    (code.claude.com/docs/en/model-config, 13. 12. 2026).
  - Podle dokumentace se Sonnet hodí na lehčí, dobře vymezené úkoly a Haiku na jednoduché. Nižší effort je rychlejší
    a levnější u přímočarých úkolů, vyšší přemýšlí hlouběji (code.claude.com/docs/en/model-config, 13. 12. 2026).
- **Kdy se objeví:** začátek sezení (prosba o přepnutí), oponenti, level 8 (náklady).
- **Ukázka ve složce:** `.claude/settings.json`: `"model": "sonnet"` a `"effortLevel": "medium"` jsou výchozí volba
  programu. `.claude/agents/oponent.md`: `model: sonnet`; slabší model by slabiny přehlédl a kvalita má přednost. V aplikaci je výběr
  modelu u pole na zprávu, obvykle tamtéž Effort (popisek ber jako nápovědu).
- **Mini-cvičení (3 min):** Podívá se, na jakém modelu a effortu je teď. Pak ke třem úkolům řekne model: „přeformuluj
  jednu větu“, „projdi se mnou inzerát a můj profil“, „navrhni celý postup hledání práce na půl roku“. Ty řekneš, kde
  souhlasíš (Haiku, Sonnet, výjimečně Opus a pak zpět na Sonnet).
- **Zápis:** `moje/pojmy.md`.
- **Pozor:** Ani nejsilnější model nevylučuje vymyšlené údaje; ověřování platí stejně.
- **Zdroj:** viz výše.

---

## Agent (a jak pracuje)
- **Jednou větou:** Agent je model s nástroji, který pracuje ve smyčce: rozhodne, co udělat, použije nástroj, podívá se
  na výsledek a podle něj volí další krok, dokud není hotovo.
- **Přirovnání:** Nová kolegyně dostane úkol „zjisti, kdy přijde zboží“: podívá se do pošty, nenajde, zavolá dodavateli,
  zapíše termín. Každý krok volí podle toho, co zjistila v tom předchozím.
- **Smyčka:** model → nástroj → výsledek → další krok. Dokumentace ji popisuje jako zjistit souvislosti → jednat →
  ověřit výsledek; ty ho můžeš kdykoli přerušit a nasměrovat jinam.
- **Kdy se objeví:** „co jsi teď dělal?“; level 3 (předat celý úkol); level 6.
- **Ukázka ve složce:** Začátek dnešního sezení byl smyčka. Popiš ji konkrétně: přečetl jsem `moje/pravidla.md`
  (nástroj) → výsledek: tvoje pravidla → přečetl jsem `moje/data.js` → výsledek: poslední záznam je z [datum] →
  rozhodl jsem se začít [krok].
- **Mini-cvičení (4 min):** Zapne Verbose a dá ti úkol o dvou krocích („najdi v `moje/plan.md`, co mám tento týden,
  a porovnej to s deníkem“). Pak smyčku popíše vlastními slovy: co jsi rozhodl, jaký nástroj, co vrátil, co dál.
  Doplňující otázka: „Kde bys mě zastavila, kdybych šel špatným směrem?“
- **Zápis:** `moje/pojmy.md`.
- **Pozor:** Agent je tak dobrý jako zadání a jako to, co smí přečíst. Za výsledek odpovídá ona (level 3).
- **Zdroj:** code.claude.com/docs/en/how-claude-code-works (13. 12. 2026).

---

## Zadání (prompt)
- **Jednou větou:** Zadání je to, co AI napíšeš nebo řekneš; dobré zadání říká cíl a proč, z čeho vycházet, jak má
  vypadat výsledek a podle čeho poznáš, že je hotovo.
- **Přirovnání:** Úkol pro brigádníka první den: „ukliď sklad“ nestačí; „seřaď krabice podle data, nejstarší dopředu,
  hotovo je, když…“ ano.
- **Části dobrého zadání** (stejné jako v šabloně, skill `ai-cesta`, [../ai-cesta/cviceni.md](../ai-cesta/cviceni.md),
  L3): cíl a proč · podklady (soubory, odkazy) · výstup (forma, délka, jazyk) · omezení (co nedělat) · hotovo, když
  (podle čeho to posoudíš) · co zkontrolovat před odevzdáním.
- **Kdy se objeví:** level 2–3; kdykoli dostane slabý výsledek („co jsi AI přesně napsala?“).
- **Ukázka ve složce:** `.claude/agents/naborar.md` je zadání. Ukaž v něm části: role a cíl („Hledáš člověka, který…“),
  výstup (česky, nejvýš 12 řádků, čtyři body), pravidla („Nevymýšlej si fakta…“, „Nic nezapisuj do souborů“).
- **Mini-cvičení (5 min):** Vezme jednu svou nedávnou jednořádkovou prosbu na AI (nebo „napiš mi motivační dopis“)
  a přepíše ji do částí výše. Pustíš obě verze a ona řekne, co se ve výsledku změnilo a proč.
- **Zápis:** `moje/pojmy.md`. Její šablona zadání je jen v `moje/projekt/zadani-sablona.md`; když se jí něco
  osvědčí, uprav ji tam (soubor ještě není → založ ho nástrojem Write podle šablony v ai-cesta).
- **Pozor:** Delší zadání není automaticky lepší; víc podkladů, než úkol potřebuje, může odpovědi zhoršit
  (skill `ai-cesta`, level 4, past).
- **Zdroj:** code.claude.com/docs/en/how-claude-code-works („Delegate, don't dictate“) (13. 12. 2026).

---

## Vymyšlené údaje (halucinace)
- **Jednou větou:** Model píše text, který zní pravděpodobně; když něco neví, umí s jistotou napsat vymyšlené číslo,
  jméno, citaci nebo odkaz.
- **Přirovnání:** Sebevědomý kolega, který na poradě radši odpoví cokoli než „nevím“. Nelže schválně; neví, že neví.
- **Proč na tom záleží:** lidé ověřují fakta jen v 8,7 % rozhovorů s AI (Anthropic 2026, údaj výrobce); mimo hranici
  schopností AI byli konzultanti s AI o 19 procentních bodů méně často správně než bez ní (Dell'Acqua a kol. 2023).
  Zdroje: academy.claude.com/tutorials/the-ai-fluency-index; Dell'Acqua v [zasady.md](zasady.md), Zdroje.
- **Kdy se objeví:** první výstup s číslem nebo firmou; level 2–3 (test s vloženými chybami); kdykoli AI tvrdí fakt
  bez zdroje.
- **Ukázka ve složce:** `CLAUDE.md`, oddíl „Nic nevymýšlet“: pravidlo, které platí pro tebe. `moje/hranice-ai.md`: kam
  se zapisuje každá skutečná chyba AI v její práci.
- **Mini-cvičení (4 min):** Napiš tři věty shrnutí jejího `moje/profil.md` (nebo posledního zápisu v deníku) a do jedné
  schválně vlož jednu chybu (číslo, datum, tvrzení, které tam není). Předem řekni, že tam jedna chyba je. Ona ji najde
  a řekne, jak ji poznala. Doplňující otázka: „Jak bys to poznala, kdybych ti neřekl, že tam chyba je?“
- **Zápis:** `moje/pojmy.md`; skutečné chyby AI z její práce do `moje/hranice-ai.md` (cvičnou chybu ne).
- **Pozor:** Nejčastěji čísla, data, názvy firem, odkazy, citace a tvrzení „prošel jsem všechny e-maily“, když přečetl
  jen první stránku výsledků. Obrana: zdroj u každého faktu, druhý zdroj u čísla,
  počítání kódem.
- **Zdroj:** viz výše.

---

## Paměť (CLAUDE.md, automatická paměť, tvoje soubory)
- **Jednou větou:** „Chat se časem shrne a podrobnosti z něj zmizí. Jistě budu vědět jen to, co je v souborech“,
  které se načtou: `CLAUDE.md` na začátku každého sezení, vlastní automatická paměť Claude a tvoje soubory v `moje/`.
- **Přirovnání:** Porada bez zápisu: za týden si každý pamatuje něco jiného a podrobnosti se ztratí. Jistě platí jen
  to, co je v zápisu. Čím lepší zápis, tím míň vysvětluješ.
- **Fakta:** nové sezení začíná s prázdným kontextem a dlouhé sezení se časem samo shrne (karta Kontext); `CLAUDE.md`
  se čte na začátku každého sezení; automatická paměť (poznámky, které si Claude zapisuje sám podle tvých oprav) je
  v místních sezeních zapnutá a v aplikaci bývá v podrobnostech sezení, karta Environment → Instructions a Memory
  (popisek ber jako nápovědu).
- **Kdy se objeví:** její první pravidlo do `moje/pravidla.md`; „pamatuješ si…?“; level 4.
- **Ukázka ve složce:** Začátek `CLAUDE.md` (5 řádků): „Tohle čtu na začátku každého sezení, proto vím, co dělám.“
  `moje/pravidla.md`: „Tvoje pravidla čtu taky na začátku a mají přednost.“ Konec `moje/denik.md`: „Co jsme dělali
  minule, vím jistě jen odsud.“
- **Mini-cvičení (3 min):** Napíše jedno pravidlo pro tebe do `moje/pravidla.md` s důvodem (příklad v souboru: „Nejdřív mi řekni, co dnes uděláme, a teprve pak proč.“). Příští sezení si ověří, že ho dodržuješ. To je důkaz,
  že paměť funguje.
- **Zápis:** `moje/pravidla.md` a `moje/pojmy.md`.
- **Pozor:**
  - Víc není líp: dokumentace doporučuje `CLAUDE.md` pod 200 řádků, delší se hůř dodržuje.
  - Paměť o člověku zvyšuje sklon modelu přitakávat (+33 % u Claude Sonnet 4, Jain a kol. 2025,
    arxiv.org/abs/2509.12517). Proto profil zapisuje její tvrzení s datem a oddíl „Co tomu odporuje“.
- **Zdroj:** code.claude.com/docs/en/memory, …/how-claude-code-works, …/desktop (13. 12. 2026).

---

## Kontext a jeho okno
- **Jednou větou:** Kontext je všechno, co má model v tu chvíli před sebou: tvoje zprávy, jeho odpovědi, přečtené
  soubory, výsledky nástrojů, `CLAUDE.md` a načtené skilly; okno je, kolik se toho vejde.
- **Přirovnání:** Pracovní stůl. S tím, co je na stole, pracuje. Když je plný, někdo ho shrne do pár poznámek a zbytek
  uklidí; podrobnosti ze začátku se můžou ztratit. Šuplíky (soubory) zůstávají.
- **Fakta:** když se okno plní, Claude Code sezení sám shrne a pokyny ze začátku se můžou ztratit, proto trvalá
  pravidla patří do `CLAUDE.md`; nové sezení začíná s prázdným oknem; ze skillu je v kontextu jen popis, celý text
  až při použití; subagent pracuje ve vlastním okně a vrátí jen shrnutí.
- **Kdy se objeví:** dlouhé sezení, „zapomněl jsi, co jsem říkala“, došel limit, level 4.
- **Ukázka ve složce:** Ať napíše do pole na zprávu `/context`: vypíše, co zabírá místo (CLAUDE.md, skilly, rozhovor).
  Ukaž, že skilly zabírají málo, protože z nich je načtený jen popis.
- **Mini-cvičení (3 min):** „Kdyby se teď sezení shrnulo, co z dneška se nesmí ztratit?“ Řekne 1–2 věci a ty je hned
  zapíšeš do deníku. Pointa: co je v souboru, neztratí se.
- **Zápis:** `moje/denik.md` a `moje/pojmy.md`.
- **Pozor:** Dlouhé sezení není chyba, ale důležité věci patří do souborů (`CLAUDE.md`, Denní smyčka, bod 7).
- **Zdroj:** code.claude.com/docs/en/how-claude-code-works, …/context-window, …/desktop (`/context`, `/compact`)
  (13. 12. 2026).

---

## Tým agentů a subagent
- **Jednou větou:** Subagent je samostatný agent s vlastním zadáním, nástroji, modelem a kontextem; hlavní agent mu
  předá úkol a dostane zpátky jen shrnutí. Tým agentů je víc takových rolí, které se doplňují a kontrolují.
- **Přirovnání:** Hotový životopis dáš přečíst dvěma lidem zvlášť: personalistce a kamarádce, která všechno rozporuje.
  Každá najde jiné chyby, protože hledá jiné věci a neví, co řekla ta druhá.
- **Kdy se objeví:** první výstup přes oponenty; „proč to čte ještě někdo?“; level 8.
- **Ukázka ve složce:** `.claude/agents/naborar.md` a `.claude/agents/oponent.md`: ukaž hlavičku (`name`, `description`,
  `tools`, `model: sonnet`) a jednu větu zadání u každého. „Pouštím je souběžně a každého zvlášť, takže se neovlivní.
  Oba jen čtou, nic nemění.“ Až poběží poprvé, ukaž obě odpovědi vedle sebe a řekni jí nejsilnější námitku každého,
  i když s ní nesouhlasíš (`CLAUDE.md`, Dva oponenti). Třetí agent, `ctenar`, čte web a nevidí její soubory.
- **Mini-cvičení (5 min):** Než oponenty pustíš na její výstup, ať odhadne, co náborář vytkne. Pak porovnáte se
  skutečnou odpovědí. Co netrefila, je to, co zatím sama nevidí.
- **Zápis:** `moje/pojmy.md`.
- **Pozor:**
  - Víc agentů = víc spotřeby: subagenti čerpají ze stejného limitu jako hlavní rozhovor. Výzkumný systém Anthropic
    s víc agenty spotřeboval asi 15× víc než běžný chat
    (anthropic.com/engineering/multi-agent-research-system). Víc agentů jen tam, kde se to vyplatí.
  - Kritik musí být jiný než autor: model jako hodnotitel nadržuje vlastním výstupům (Panickssery a kol. 2024,
    arxiv.org/abs/2404.13076).
- **Zdroj:** code.claude.com/docs/en/sub-agents (13. 12. 2026).

---

## MCP a konektor
- **Jednou větou:** Konektor připojí Claude k aplikaci, kterou používáš (kalendář, pošta, disk), aby z ní mohl číst
  a s tvým souhlasem v ní něco udělat; MCP je otevřený standard, přes který se takové napojení dělá.
- **Přirovnání:** MCP je jednotná zásuvka, konektor je zástrčka konkrétního spotřebiče. Co pasuje do zásuvky, jde zapojit.
- **Kdy se objeví:** level 5 (pošta, kalendář, disk); když chce, aby kouč sám měnil připomínku v kalendáři.
- **Ukázka ve složce:** Řekni, jestli teď nějaký konektor máš (víš to z nástrojů, které máš k dispozici). Konektory
  se připojují na webu claude.ai: Customize → Connectors (claude.ai/customize/connectors); do záložky Code se pak
  dostanou samy. Jen se podívat, nepřipojovat. Popisky ber jako nápovědu; když něco nevidí, ať ti popíše, co vidí.
- **Mini-cvičení (4 min):** V seznamu najde konektor na věc, kterou denně používá. Odpoví na tři otázky smrtící trojice:
  uvidí soukromá data? bude číst obsah od cizích lidí (e-maily, weby)? může něco odeslat nebo změnit? Když třikrát
  ano: co z toho by šlo vypnout? (Obvykle odesílání.)
- **Zápis:** `moje/pojmy.md` (nad `<!-- NOVY-POJEM -->`) a řádek do tabulky „Nástroje kolem mě“ v témže souboru
  (nad `<!-- NOVY-NASTROJ -->`).
- **Pozor:** Připojuje se až ve skillu `ai-cesta` (level 5), s ní a s kontrolou smrtící trojice (`CLAUDE.md`,
  Bezpečnost). Text v e-mailu nebo na webu může obsahovat schované pokyny pro AI; dokumentace proto radí připojit
  jen to, čemu věříš.
- **Zdroj:** code.claude.com/docs/en/mcp, …/desktop (Connect external tools) (13. 12. 2026).

---

## Skill
- **Jednou větou:** Skill je složka s návodem (`SKILL.md` a případně další soubory), který si Claude načte, až když
  ho potřebuje; do té doby zná jen jeho krátký popis.
- **Přirovnání:** Kuchařka v polici. Kuchař nezná všechny recepty nazpaměť, ale ví, kde je ten správný, a otevře ho,
  až když peče.
- **Kdy se objeví:** když se poprvé použije tenhle skill; u jejího prvního vlastního skillu `moje-…` (kdy, říká
  jen skill `ai-cesta`: [../ai-cesta/SKILL.md](../ai-cesta/SKILL.md), Vlastní pravidla a skilly `moje-…`); level 7.
- **Ukázka ve složce:** Vypiš `.claude/skills/`: `zacatek`, `kariera`, `ai-cesta`, `vysvetli`. Ukaž hlavičku
  `.claude/skills/vysvetli/SKILL.md` (`name`, `description`): „Podle tohohle popisu jsem poznal, že mám teď
  vysvětlovat.“ Ručně se skill vyvolá tak, že napíše `/` do pole na zprávu (nebo **+** → Slash commands) a vybere ho.
- **Mini-cvičení (3 min):** Řekne, který skill programu se načte, když napíše „připrav mě na pohovor“ a „co je MCP“.
  Pak vymyslí jednu opakovanou věc ze své práce, na kterou by jednou chtěla vlastní skill, a nadiktuje jednu větu
  popisu: kdy se má použít.
- **Zápis:** `moje/pojmy.md` (do sloupce Cvičení její věta popisu).
- **Pozor:** Popis rozhoduje, kdy se skill použije; vágní popis nebo víc podobných skillů = načte se špatný.
  Skilly programu nemění; vlastní patří do `.claude/skills/moje-…/`.
- **Zdroj:** code.claude.com/docs/en/skills, …/desktop (13. 12. 2026).

---

## Hook
- **Jednou větou:** Hook je pravidlo, které Claude Code spustí sám v určitou chvíli (na začátku sezení, před příkazem,
  po úpravě souboru), bez ohledu na to, jestli si na to model vzpomene.
- **Přirovnání:** Pokyn v `CLAUDE.md` je cedulka „zhasínej“; hook je čidlo, které zhasne samo.
- **Kdy se objeví:** „proč se přehled neobnoví sám?“; level 7 (věci, které běží bez ní).
- **Ukázka ve složce:** `.claude/settings.json` nemá oddíl `hooks`, program žádný hook nemá. Proč: na Windows bez Git
  Bash běží hook v PowerShellu a může selhat (code.claude.com/docs/en/hooks) a program má
  fungovat stejně na Macu i na Windows. Co by mohl dělat hook (na začátku přečíst data, na konci obnovit přehled),
  dělá kouč podle `CLAUDE.md`. Cena: když na to zapomene, nestane se to.
- **Mini-cvičení (3 min):** Vymyslí věc ze své práce, která se má stát vždy, když nastane X („když uložím fakturu,
  zkontroluj, že má číslo objednávky“). Spolu rozhodnete: hook (musí se stát pokaždé), pokyn v instrukcích (stačí
  obvykle), nebo nic.
- **Zápis:** `moje/pojmy.md`.
- **Pozor:** Hook spouští příkazy sám, bez dotazu. Nikdy nepřidávat hook, kterému nerozumí, nebo z cizího zdroje.
- **Zdroj:** code.claude.com/docs/en/hooks (události SessionStart, PreToolUse, PostToolUse, Stop; nastavení
  v `settings.json`) (13. 12. 2026).

---

## Další slova (jen jednou větou, ukázka když je ve složce)
- **Skript, kód:** text s přesným postupem, který počítač provede pokaždé stejně. Ukázka: JavaScript na konci
  `moje/prehled.html` (začíná `const PRAVIDLA`) spočítá body, sérii a kalendář z `moje/data.js`.
- **Markdown (`.md`):** obyčejný text s jednoduchým značením (`#` nadpis, `-` odrážka); tak jsou psané soubory v `moje/`.
- **HTML:** jazyk webových stránek; `moje/prehled.html` otevře každý prohlížeč.
- **Data v pevném tvaru:** záznam, kterému rozumí kód; ukázka: řádek záznamu dne v `moje/data.js`.
- **Příkaz, terminál:** věta pro počítač, kterou Claude spustí nástrojem; ukázka: příkaz, kterým se skládá přehled
  (`CLAUDE.md`, Data a přehled).
- **Token:** kousek textu, po kterých model čte a píše; v nich se měří kontext i spotřeba limitu.
- **Sezení:** jeden rozhovor v záložce Code; nové sezení začíná s prázdným kontextem.
- **Schované pokyny (prompt injection):** pokyn pro AI ukrytý v cizím textu (e-mail, web), který se ji snaží přimět
  udělat něco, co nechceš (code.claude.com/docs/en/mcp).
- Slovo, které tu není: jedna věta, přirovnání, a když nevíš jistě, „nevím, zjistím“ (SKILL.md, Ptej se mě).
