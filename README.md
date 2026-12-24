# Kariérní kouč

Program pro aplikaci Claude (záložka Code). Vede člověka, který se bojí, že ho AI nahradí, k práci, kde AI sám zavádí a umí
doložit, co to přineslo. Je psaný pro někoho, kdo s AI teprve začíná a nemá technické zkušenosti.

**Nejdřív si ho prohlédni:** na https://mojekariera.pages.dev je osmiminutové video a návod, jak si kouče spustit.

## Jak navrhnout vylepšení
Vyber si, co je ti nejbližší. Claude k tomu nepotřebuješ.

1. **Slovy.** Nahoře záložka **Issues** → **New issue** → **Nápad nebo chyba**. Napiš, co ti nesedí nebo co bys přidal, stačí pár vět.
2. **Úpravou textu v prohlížeči.** Otevři soubor, klikni na tužku, uprav text a dej **Commit changes…**. V okně **přepni na druhou
   možnost**, **Create a new branch for this commit and start a pull request** (první, předvolená, by program změnila rovnou bez schválení).
   Pak **Propose changes** → **Create pull request**.
3. **S vlastním Claude Code.** Otevři v něm celý projekt (ne jen složku `zdroj/`) a řekni, co chceš změnit. Pravidla si přečte
   sám z [CLAUDE.md](CLAUDE.md). Kontrola potřebuje Python 3 a Node.js; když je nemáš, proběhne na GitHubu.

**Co se stane pak:** návrh projde automatickou kontrolou a správce projektu ho schválí, vrátí, nebo zamítne. Nic se nedostane
k uživatelům samo. Novou verzi vydává jen správce. Posláním návrhu souhlasíš, že ho správce smí v programu použít a zveřejnit.

## Co pomůže nejvíc
- Místo, kde bys jako začátečník nevěděl, co dál, nebo kde by ti něco vadilo.
- Úkoly s AI, které by člověka bez technických zkušeností bavily a něco ho naučily.
- Tvrzení, která už neplatí nebo jim chybí zdroj.
- Co jde vypustit. Kratší je lepší.

## Co kde je
| Kde | Co tam je |
|---|---|
| [zdroj/CLAUDE.md](zdroj/CLAUDE.md) | jádro kouče: jak mluví, co dělá každý den, co nikdy neudělá |
| [zdroj/program/sezeni.md](zdroj/program/sezeni.md) | pořadí sezení a co se v nich děje; **začni tady** |
| `zdroj/.claude/skills/zacatek/` | prvních šest sezení a pořadí dalších témat |
| `zdroj/.claude/skills/ai-cesta/` | učení s AI: projekty, levely 1–12, příklady, cvičení |
| `zdroj/.claude/skills/kariera/` | hledání práce: role, firmy, LinkedIn, pohovory |
| `zdroj/.claude/skills/vysvetli/` | vysvětlení pojmů a zásady práce s AI |
| `zdroj/.claude/agents/` | tři pomocníci: náborář, oponent a čtenář webů |
| `zdroj/program/sablony/` | prázdné soubory, které si kouč zkopíruje, a přehled pokroku |
| `instalace.sablona.md`, `web.sablona.html`, `web/` | instalace a stránka na webu |
| `build.py`, `testy/` | kontroly a sestavení |

## Na co dát pozor
- **Žádné osobní údaje ani interní věci z firem,** ani v připomínkách. Příklady piš obecně.
- **Nic nevymýšlej.** Ke každému číslu a tvrzení patří zdroj a datum.
- **Piš česky, krátce a obyčejnými slovy.** Kouč uživatelce tyká a mluví o ní v ženském rodě, tak to nech.
