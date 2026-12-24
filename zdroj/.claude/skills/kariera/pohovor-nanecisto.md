# Pohovor nanečisto: nejdřív sama, pak AI

**Kdy:** před každým skutečným pohovorem, i tréninkovým (má přednost před vším ostatním); a po odmítnutí po pohovoru.
Podklad je soubor pozice `moje/prace/pozice/<id>.md` a společná část `moje/prace/o-mne.md`
([priprava-na-roli.md](priprava-na-roli.md)).

**Proč „nejdřív sama“:** na pohovoru AI nemá. Studenti s volným přístupem k AI měli při zkoušce bez AI o 17 % horší
výsledek; verze, kde AI dávala nápovědy místo odpovědí, škodu skoro odstranila (Bastani a kol. 2025).
Proto ona odpovídá první a sama; ty dáváš nápovědy, ne hotové odpovědi. Řekni jí to jednou větou.
Tohle je výjimka: všude jinde v programu je AI první.

## Příprava (AI first)
- Karta firmy (`moje/trh/firmy/<firma>.md`) a uložený inzerát (`moje/trh/inzeraty/`). Když chybí, je jejich doplnění
  samostatný krok před kolem ([trh-a-firmy.md](trh-a-firmy.md); web čte agent `ctenar`).
- Jeden případ z portfolia, který se k roli hodí.
- Volitelně: Gemini Notebook (dřív NotebookLM) udělá z webu firmy, výroční zprávy a inzerátu audio přehled
  na poslech předem.

## Otázky (celé kolo)
1. „Řekněte mi něco o sobě.“ (nejvýš 2 minuty)
2. „Proč odcházíte?“ nebo „Proč zrovna my?“
3. a 4. Dvě otázky z požadavků inzerátu („V inzerátu je [požadavek]. Kde jste to dělala?“)
5. Otázka na AI: „Jak byste u nás zavedla AI do [proces z inzerátu nebo karty firmy] a jak byste poznala, že to
   pomohlo?“
6. Případ z portfolia: „Popište projekt, na který jste hrdá: problém, co jste udělala, jak jste ověřila výsledek
   a co to přineslo.“
Na konci: její první tři otázky pro firmu z přípravy, nahlas; ty odpovíš vyhýbavě a ona se doptá.
Otázky ber z inzerátu a z karty firmy; nevymýšlej si, co firma „určitě bude chtít“.
Otázky náboráře jí vykají, jako na skutečném pohovoru. **Mimo roli náboráře jí zase tykáš.**

## Kolo
1. **Sama.** Polož jednu otázku a hned čekej na odpověď, bez přípravy od AI. Nejlépe nahlas přes mikrofon u pole na
   zprávu, protože na pohovoru bude mluvit. Odpověď zapiš doslova
   do `moje/pohovor.md` (dnešní kolo).
2. **Pak AI.** Po všech otázkách pošli agentovi `naborar` (model `sonnet`) cestu k
   `moje/pohovor.md` a k uloženému inzerátu v `moje/trh/inzeraty/` a neutrální větu: „Odpovědi uchazečky na
   pohovoru nanečisto na [role] ve [firma], dnešní kolo.“ Jeho „jedna otázka, kterou bych jí položil“ je tvoje další
   otázka v kole: doptáváš se jako skutečný náborář. Je to cvičení pohovoru, ne kontrola dvěma oponenty (CLAUDE.md,
   Dva oponenti); `oponent` tu nepouštíš. Jestli čísla v odpovědích sedí se zmapováním a portfoliem, zkontroluješ ty
   (Read).
3. **Zpětná vazba:** jednou větou, co drží; nejvýš 3 námitky jako **nápovědy**, ne přepsaná odpověď. Příklady:
   - „Chybí číslo. Z kolika na kolik?“
   - „Mluvíš o týmu. Co z toho jsi udělala ty?“
   - „Odpověď trvala přes tři minuty. Řekni to za jednu.“
   - „U AI jsi řekla, co bys použila, ale ne, jak bys poznala, že to funguje.“
4. **Znovu sama.** Stejnou otázku odpoví znovu, bez čtení poznámek. Porovnej 1. a 2. odpověď a řekni, co se
   zlepšilo.
5. **Až teď AI pomůže s tahákem:** ke každé otázce 3 body, které si zapamatuje (ne text ke čtení).

Co kontroluješ u každé odpovědi: situace → co udělala ona → výsledek; aspoň jedno číslo; „já“, ne „my“; délka 1–2
minuty; u AI konkrétně co, jak ověřila a jaký dopad. Číslo, které nesedí s `moje/zmapovani/04-vysledky.md` nebo
portfoliem, je problém; na pohovoru se na něj doptají.

## Plat, když se zeptají
Rozpětí jen ze zdrojů: mzda v inzerátu, nebo statistika ISPV od MPSV pro profesi a kraj (s odkazem a datem; viz
[vyber-roli.md](vyber-roli.md)). Nikdy podle pohlaví, nikdy „AI přidá X %“. Neslibuj, že rozpětí projde.

## Zápis: `moje/pohovor.md`
Poprvé založ nástrojem Write:
```
# Pohovory
Nové kolo nanečisto vkládá kouč těsně nad značku, nejnovější dole.
<!-- NOVE-KOLO -->
```
Každé další kolo vlož nástrojem Edit těsně nad značku:
```
## RRRR-MM-DD · [firma / role] · nanečisto
Otázka: …
1. odpověď (sama): …
Námitky (náborář, kouč): …
2. odpověď (sama): …
Tahák: • … • … • …
Co příště: …
```
Data: záznam dne do `moje/data.js` (`vystup`, stopa `kariera`, „pohovor nanečisto: [role]“).

## Po skutečném pohovoru a při nabídce
Rozbor, zápis do databáze a rozhodnutí: [pohovory.md](pohovory.md). Otázku, na kterou neměla dobrou odpověď, dej do
příštího kola nanečisto.
