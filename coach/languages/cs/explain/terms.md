# explain/terms.md: schválené české věty

## Term cards
- the app differs from the description: „Popiš mi, co tam vidíš.“

## Permission (Allow)
- term: „Povolení (Allow)“
- in one sentence: „Než Claude udělá něco, co mění věci nebo jde ven (spustí příkaz, upraví soubor, hledá na webu), zeptá se tě; na čtení souborů v téhle
  složce se neptá. V režimu Auto se většinou neptá vůbec, riskantní kroky kontroluje druhý model. Proto se tě před odesláním, zveřejněním nebo smazáním zeptám já tady v chatu.“
- comparison: „Kolegyně, která tě zastupuje, ti zavolá: ‚Můžu poslat tu objednávku?‘ Ty víš, co posílá, a řekneš ano, nebo ne.“
- the `allow` section: „Tohle je povolené předem, na to se neptám.“
- example of a rule: „U odesílání se mě vždycky zeptej znovu.“

## Tool
- term: „Nástroj (tool)“
- in one sentence: „Nástroj je jedna konkrétní činnost, kterou Claude umí udělat místo psaní textu: přečíst soubor, upravit soubor, spustit příkaz, hledat na
  webu, zveřejnit artefakt.“
- comparison: „Model je hlava, nástroje jsou ruce. Bez nich umí jen radit, s nimi umí práci udělat.“
- three tools at the end of a session: „Teď přečtu `my/data.js` (čtení), vložím do něj dnešní záznam (úprava) a spustím příkaz, který z něj složí přehled
  (příkaz).“
- the recruiter's tools: „Náborář smí číst soubory, ale nemá nástroj na zápis ani na web.“
- the web reader's tools: „Čtenář čte web, ale tvoje soubory nevidí. Nástroje rozhodují, co agent může.“
- small task in the exercise: „Najdi v mém deníku, co jsem slíbila na dnešek.“
- the search found nothing: „Nenašel jsem.“

## Artifact
- term: „Artefakt“
- in one sentence: „Artefakt je webová stránka, kterou Claude ze sezení zveřejní na soukromé adrese na claude.ai; vidíš ji jen ty, dokud ji sama nesdílíš.“
- comparison: „Nástěnka u tebe doma: kouč na ni po každém sezení připíchne nový stav, ale kdo ji uvidí, rozhoduješ ty.“
- the overview in the folder: „Je to stejná stránka, jen na webu; soubor u tebe je záloha.“

## Model and effort
- term: „Model a effort“
- in one sentence: „Model je ‚mozek‘, který odpovídá (od nejlehčího Haiku přes Sonnet a Opus po Fable); effort říká, jak důkladně přemýšlí, než odpoví.“
- comparison: „Na rychlou drobnost pošleš brigádníka (Haiku), na běžnou práci zkušenou kolegyni (Sonnet), na těžký návrh specialistu (Opus). Effort je, kolik
  času jim dáš na rozmyšlenou.“
- three tasks in the exercise: „Přeformuluj jednu větu.“, „Projdi se mnou inzerát a můj profil.“, „Navrhni celý postup hledání práce na půl roku.“

## Agent (and how it works)
- term: „Agent“
- in one sentence: „Agent je model s nástroji, který pracuje ve smyčce: rozhodne, co udělat, použije nástroj, podívá se na výsledek a podle něj volí další
  krok, dokud není hotovo.“
- comparison: „Nová kolegyně dostane úkol ‚zjisti, kdy přijde zboží‘: podívá se do pošty, nenajde, zavolá dodavateli, zapíše termín. Každý krok volí podle
  toho, co zjistila v tom předchozím.“
- today's loop: „Přečetl jsem `my/rules.md` (nástroj) → výsledek: tvoje pravidla → přečetl jsem `my/data.js` → výsledek: poslední záznam je z [datum] → rozhodl
  jsem se začít [krok].“
- task with two steps: „Najdi v `my/plan.md`, co mám tento týden, a porovnej to s deníkem.“
- follow-up question: „Kde bys mě zastavila, kdybych šel špatným směrem?“

## Brief (prompt)
- term: „Zadání (prompt)“
- in one sentence: „Zadání je to, co AI napíšeš nebo řekneš; dobré zadání říká cíl a proč, z čeho vycházet, jak má vypadat výsledek a podle čeho poznáš, že je
  hotovo.“
- comparison: „Úkol pro brigádníka první den: ‚ukliď sklad‘ nestačí; ‚seřaď krabice podle data, nejstarší dopředu, hotovo je, když…‘ ano.“
- parts of a good brief: „cíl a proč“, „podklady“, „výstup (forma, délka, jazyk)“, „omezení (co nedělat)“, „hotovo, když“, „co zkontrolovat před odevzdáním“
- weak result: „Co jsi AI přesně napsala?“
- one-line request in the exercise: „Napiš mi motivační dopis.“

## Made-up facts (hallucination)
- term: „Vymyšlené údaje (halucinace)“
- in one sentence: „Model píše text, který zní pravděpodobně; když něco neví, umí s jistotou napsat vymyšlené číslo, jméno, citaci nebo odkaz.“
- comparison: „Sebevědomý kolega, který na poradě radši odpoví cokoli než ‚nevím‘. Nelže schválně; neví, že neví.“
- follow-up question: „Jak bys to poznala, kdybych ti neřekl, že tam chyba je?“

## Memory (CLAUDE.md, auto memory, the user's files)
- term: „Paměť“
- in one sentence: „Chat se časem shrne a podrobnosti z něj zmizí. Jistě budu vědět jen to, co je v souborech, které se načtou: `CLAUDE.md` na začátku každého
  sezení, vlastní automatická paměť Claude a tvoje soubory v `my/`.“
- comparison: „Porada bez zápisu: za týden si každý pamatuje něco jiného a podrobnosti se ztratí. Jistě platí jen to, co je v zápisu. Čím lepší zápis, tím míň
  vysvětluješ.“
- the beginning of `CLAUDE.md`: „Tohle čtu na začátku každého sezení, proto vím, co dělám.“
- `my/rules.md`: „Tvoje pravidla čtu taky na začátku a mají přednost.“
- the end of `my/journal.md`: „Co jsme dělali minule, vím jistě jen odsud.“
- example of a rule: „Nejdřív mi řekni, co dnes uděláme, a teprve pak proč.“

## Context and its window
- term: „Kontext a jeho okno“
- in one sentence: „Kontext je všechno, co má model v tu chvíli před sebou: tvoje zprávy, jeho odpovědi, přečtené soubory, výsledky nástrojů, `CLAUDE.md` a
  načtené skilly; okno je, kolik se toho vejde.“
- comparison: „Pracovní stůl. S tím, co je na stole, pracuje. Když je plný, někdo ho shrne do pár poznámek a zbytek uklidí; podrobnosti ze začátku se můžou
  ztratit. Šuplíky (soubory) zůstávají.“
- mini-exercise: „Kdyby se teď sezení shrnulo, co z dneška se nesmí ztratit?“

## Team of agents and subagent
- term: „Tým agentů a subagent“
- in one sentence: „Subagent je samostatný agent s vlastním zadáním, nástroji, modelem a kontextem; hlavní agent mu předá úkol a dostane zpátky jen shrnutí.
  Tým agentů je víc takových rolí, které se doplňují a kontrolují.“
- comparison: „Hotový životopis dáš přečíst dvěma lidem zvlášť: personalistce a kamarádce, která všechno rozporuje. Každá najde jiné chyby, protože hledá jiné
  věci a neví, co řekla ta druhá.“
- the two agents' headers: „Pouštím je souběžně a každého zvlášť, takže se neovlivní. Oba jen čtou, nic nemění.“

## MCP and connector
- term: „MCP a konektor“
- in one sentence: „Konektor připojí Claude k aplikaci, kterou používáš (kalendář, pošta, disk), aby z ní mohl číst a s tvým souhlasem v ní něco udělat; MCP je
  otevřený standard, přes který se takové napojení dělá.“
- comparison: „MCP je jednotná zásuvka, konektor je zástrčka konkrétního spotřebiče. Co pasuje do zásuvky, jde zapojit.“
- three questions in the exercise, one at a time: „Uvidí soukromá data?“, „Bude číst obsah od cizích lidí, třeba e-maily nebo weby?“, „Může něco odeslat nebo
  změnit?“
- three times yes: „Co z toho by šlo vypnout?“

## Skill
- term: „Skill“
- in one sentence: „Skill je složka s návodem (`SKILL.md` a případně další soubory), který si Claude načte, až když ho potřebuje; do té doby zná jen jeho
  krátký popis.“
- comparison: „Kuchařka v polici. Kuchař nezná všechny recepty nazpaměť, ale ví, kde je ten správný, a otevře ho, až když peče.“
- the header of this skill: „Podle tohohle popisu jsem poznal, že mám teď vysvětlovat.“
- two requests in the exercise: „Připrav mě na pohovor.“, „Co je MCP?“

## Hook
- term: „Hook“
- in one sentence: „Hook je pravidlo, které Claude Code spustí sám v určitou chvíli (na začátku sezení, před příkazem, po úpravě souboru), bez ohledu na to,
  jestli si na to model vzpomene.“
- comparison: „Pokyn v `CLAUDE.md` je cedulka ‚zhasínej‘; hook je čidlo, které zhasne samo.“
- example in the exercise: „Když uložím fakturu, zkontroluj, že má číslo objednávky.“

## Other words (one sentence only, a demonstration when it is in the folder)
- script, code: „Text s přesným postupem, který počítač provede pokaždé stejně.“
- Markdown: „Obyčejný text s jednoduchým značením (`#` nadpis, `-` odrážka).“
- HTML: „Jazyk webových stránek.“
- data in a fixed form (data v pevném tvaru): „Záznam, kterému rozumí kód.“
- command, terminal (příkaz, terminál): „Věta pro počítač, kterou Claude spustí nástrojem.“
- token: „Kousek textu; po takových kouscích model čte a píše a měří se v nich kontext i spotřeba limitu.“
- session (sezení): „Jeden rozhovor v záložce Code; nové sezení začíná s prázdným kontextem.“
- hidden instructions (schované pokyny, prompt injection): „Pokyn pro AI ukrytý v cizím textu (e-mail, web), který se ji snaží přimět udělat něco, co nechceš.“
- a word that isn't here: „Nevím, zjistím.“
