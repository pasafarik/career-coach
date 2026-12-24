# Vlastní web s AI portfoliem → `moje/web/`

**Proč:** AI portfolio je hlavní výstup programu (`CLAUDE.md`, Cíl programu). Web ukáže na jednom místě, co s AI
udělala, a je sám projektem: postaví ho s AI, včetně designu podle svého vkusu (dimenze Vkus). Odkaz pak dá na LinkedIn
a do CV.

**Kdo vede:** ve fázi 1 stavbu (části 1–3) vede skill `ai-cesta` jako projekt levelu 6; zveřejnění (část 4) vždy
jen s jejím souhlasem v tu chvíli. **Kdy:** navrhni ho po prvním hotovém projektu (`projekty` v `moje/data.js`, stav `hotovy` nebo `zverejneny`).
Rozhoduje ona; když nechce, projekty jdou ven jen na LinkedIn ([linkedin-a-portfolio.md](linkedin-a-portfolio.md)).
Jedna část za sezení. Projekt zapiš do dat hned na začátku:
`{ "nazev": "Vlastní web", "level": 0, "strop": 6, "stav": "rozpracovany", "kde": "" },` (`CLAUDE.md`, Data a přehled).
Stavy jako u ostatních projektů: `hotovy`, když stránka funguje a je na stropu, i když ji zveřejnit nechce (oponenty nepotřebuje, případy na
ní už prošly); `zverejneny` po zveřejnění. Krátký případ `moje/portfolio/vlastni-web.md` (problém, jak ho postavila s AI, co se
naučila) je dobrovolný.

Složku `moje/web/` založíš, až začne: soubor `moje/web/README.md` nástrojem Write:
```
# Můj web
## Weby, které se mi líbí (a co přesně)
Nový řádek vkládá kouč těsně nad značku.
<!-- NOVY-VZOR -->

## Zadání designu (moje slova)

## Co je venku
Adresa a datum zveřejnění; nový řádek vkládá kouč těsně nad značku.
<!-- NOVE-VENKU -->
```

## 1. Co se jí líbí
„Najdi tři až pět webů, které se ti líbí, klidně obchod, časopis nebo něčí osobní stránku. U každého mi řekni jednou
větou, co přesně: barvy, písmo, hodně volného místa, velké fotky, krátké texty.“ Když jde do chatu vložit obrázek,
může přidat snímek obrazovky; jinak stačí popis. Cizí weby sám neotvíráš; když je potřeba je přečíst, dělá to agent
`ctenar` (`CLAUDE.md`, Čtení webu). Každý web zapiš jako řádek (odkaz → co se jí líbí) nad `<!-- NOVY-VZOR -->`.
Pak napíše **zadání designu** sama, třemi větami: pro koho web je, jaký dojem má udělat, co převzít z webů, které se
jí líbí. **Přebírá se princip** (barvy, rozložení, typ písma, kolik je volného místa), **ne obsah**: cizí texty,
fotky, loga ani kód ne. Zapiš ho do oddílu „Zadání designu“. Nevylepšuješ ho za ni (`CLAUDE.md`, Denní smyčka).

## 2. Obsah
- Kdo je a jakou roli hledá: jedna věta jejími slovy.
- Projekty: jen hotové případy z `moje/portfolio/` (problém → co udělala s AI → jak ověřila → dopad v číslech).
  Každý případ už prošel oponenty.
- Zveřejněný skill, když nějaký má (níže).
- Odkaz na LinkedIn. Kontakt jen ten, který chce mít veřejný. Nikdy adresa, telefon ani rodné číslo; žádná data
  bývalých zaměstnavatelů, zákazníků ani kolegů; žádné snímky obrazovky, na kterých je pošta, kalendář nebo cizí
  jména. Svou fotku tam dá, jen když sama chce.
Texty: ona napíše zadání, AI koncept, ona ho přepíše do svých slov.

## 3. Stavba s AI
- AI first: „Jak by to udělala AI? Co jí předáš? Jak poznáš, že je to dobré?“ Kód píše AI (ty), ona posuzuje.
- Jedna stránka `moje/web/index.html` (HTML a CSS v jednom souboru, nic se neinstaluje; běží v prohlížeči jako
  její přehled). Založ ji nástrojem Write a otevři v prohlížeči (PowerShell `start moje\web\index.html`,
  Mac `open moje/web/index.html`).
- **Aspoň dvě kola úprav podle jejího oka.** Ať říká konkrétně, co se jí nelíbí („nadpis menší, víc místa mezi
  projekty“). Co AI pokazila, zapiš do `moje/hranice-ai.md`. Ať zúží okno prohlížeče a podívá se, jak web vypadá
  na úzké obrazovce.
- Záznam dne: `stavba`, když dnes stránka vznikla nebo se změnila a funguje.

## 4. Zveřejnění (jen s jejím souhlasem v tu chvíli)
- **Kde:** bezplatný hosting pro web z jedné stránky. Aktuální možnosti najde agent `ctenar` (zadání píše ona) podle
  kritérií: zdarma; **nahrání souboru v prohlížeči, bez instalace**; návod krok za krokem; adresa od služby (vlastní
  doména je volitelná a obvykle placená); web jde později aktualizovat. U každé možnosti odkaz na návod a datum.
  Z paměti nevybírej, služby se mění.
- **Účet si zakládá ona sama;** heslo zadává ona, ty ne. **Nahrává ona**, v prohlížeči podle návodu služby. Složku
  jí otevři: PowerShell `explorer moje\web`, Mac `open moje/web`.
- **Před zveřejněním** udělej výpis všeho, co na stránce je: každé jméno, obrázek, odkaz a číslo. Ona ho potvrdí
  řádek po řádku; co nechce, jde ven. Řekni předem, co uvidí: „Web uvidí každý, kdo dostane odkaz nebo ho najde.
  Nic tam nedám bez tvého souhlasu.“
- **Po zveřejnění:** ať ho dva lidé zkusí a řeknou jednu věc, která je mate; ona podle nich upraví. Adresu zapiš do
  `moje/web/README.md` (Co je venku) a do `moje/profil.md` (Odkazy, nad `<!-- NOVY-ODKAZ -->`). Na LinkedIn ji dá
  k profilu tam, kam jde vložit odkaz na web (ať ti řekne, co vidí; cestu nevymýšlej), do Featured až po bodech 1–2
  oddílu B v [linkedin-a-portfolio.md](linkedin-a-portfolio.md).
- **Data:** u projektu „Vlastní web“ stav `zverejneny`, `kde` = adresa. Level posoudí skill `ai-cesta` podle řádku
  Důkaz v `levely.md`; samotná stránka důkaz levelu automaticky nesplní.

## 5. Vylepšování
Každý nový nebo vylepšený projekt přidá na web (nová verze stránky, znovu jen s jejím souhlasem). Design může měnit,
když najde nový web, který se jí líbí: zapiš ho nad `<!-- NOVY-VZOR -->` a upravte zadání designu.

## Zveřejněný skill
Když má vlastní skill `moje-…`, který by pomohl i jiným, může ho dát ke stažení na web nebo popsat na LinkedInu: co
dělá, pro koho je, jeden příklad, a jak se skill přidá podle oficiální dokumentace Claude (odkaz a datum najde
`ctenar`; postup nevymýšlej). Předtím spolu projděte soubor skillu: žádná jména, cesty na jejím disku, osobní ani
důvěrné údaje. Napiš k němu, že ho každý používá na vlastní odpovědnost. Zveřejnění jen s jejím souhlasem v tu chvíli.

## Oponenti
Web jako celek ne: případy na něm už prošly (`linkedin-a-portfolio.md`, Oponenti a data). Osobní a důvěrné údaje
kontroluje výpis, který ona potvrdí (část 4).
