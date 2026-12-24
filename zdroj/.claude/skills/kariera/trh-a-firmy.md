# Trh a firmy: hledat moderně

**Princip:** začínáš od firem, ne od inzerátů. U každé firmy zjistíš tři věci: **co dělá, koho hledá a s kým mluvit**,
a k tomu čtvrtou pro cíl programu: **co by tam šlo zlepšit s AI** (hypotéza k ověření). Pracovní portály
neprokliká ani je nečte `ctenar`: hlídají je e-mailová upozornění, která si nastaví sama. `ctenar` čte weby firem.

Proč: nejsilnější část hledání je aktivní hledání, tedy hlásit se a oslovovat zaměstnavatele; objem hledání kvalitu
nové práce nepředpovídá (van Hooft a kol. 2021). A s kým mluvit, vede ke kontaktům (viz [kontakty-postup.md](kontakty-postup.md)).

Program **nemá hotová data o trhu ani seznam firem**. Region je v `moje/profil.md`; data najdete spolu, vždy s odkazem
a datem. Řekni jí to: „Seznam firem nemám připravený. Najdeme ho spolu a u každé věci bude odkaz, odkud je.“

## Kdo čte web
Weby firem a inzeráty na nich čte agent **`ctenar`**: vidí jen web, na její soubory nevidí (CLAUDE.md, Čtení webu).
Dostane její zadání, název a adresu (nebo místo a obor hledání) a nic z `moje/`. Výsledek do souborů zapisuješ ty.
Ty sám cizí web nečteš. Nikdy v jednom kroku nespojuj její soubory, cizí web a odeslání.


## Agent `ctenar` čte weby firem
1. Ohlas povolení: „Claude se teď zeptá, jestli smí číst stránky firem. Klikni Allow (nebo podobné tlačítko). Jen
   čte, nic neodesílá.“
2. **Zadání píše ona** ([SKILL.md](SKILL.md), Jak vedeš kariérní krok): co má agent u firmy zjistit, v jaké podobě
   a podle čeho pozná, že je hotovo. Ty se jen ptáš, po jedné otázce, na to, co chybí. Podle tohohle seznamu se ptáš,
   nediktuješ ho: co firma dělá a pro koho; jaké pozice teď hledá (s datem zveřejnění); jaké týmy nebo role tam
   jsou; zmínky o automatizaci, digitalizaci nebo AI; kontakt pro nábor. Odkaz u každého údaje a „na webu
   nenalezeno“ má `ctenar` v pravidlech sám.
3. Pusť `ctenar` na **každou firmu zvlášť**, nejvýš 3–5 naráz. Každý dostane její zadání beze změny a název a web
   firmy.
4. Výsledky slož do databáze a karet. Hypotézu o AI příležitosti navrhne ona (ty se doptáš: „Co by tam AI dělala
   a jak by se poznalo, že to pomohlo?“); vždy ji označ jako hypotézu. `ctenar` hypotézy nepíše.
5. **Ona ověří:** u každé firmy otevře dva odkazy a potvrdí, že to tam je. Nesoulad oprav a zapiš do
   `moje/hranice-ai.md` (agent viděl něco, co tam není, nebo zastaralou stránku). Co se pokazilo kvůli zadání,
   zapiš taky; zadání příště opraví ona.
6. Řekni, co se stalo, bez vymyšlených čísel: „Kolik by ti trvalo projít těch pět webů ručně? Teď to bylo čtení agenta
   a tvoje ověřování.“ Konkrétní úsporu času říkej, jen když jste ji změřili (stopky); pak je to materiál do portfolia.

**Totéž dělá později sama její aplikace** ([aplikace-prace.md](aplikace-prace.md), verze 2 a výš). Tenhle postup platí pro
prvních pár firem a pro firmy, jejichž web kód číst nesmí nebo neumí.

## Seznam firem → databáze
Firmy i pozice jsou jen v `moje/prace/databaze.js` ([aplikace-prace.md](aplikace-prace.md)); druhý seznam nezakládej.
S kým mluvit a hypotéza o AI patří do karty firmy (níže). Jméno člověka jen z veřejného zdroje nebo z `moje/kontakty.md`.

## Karta firmy → `moje/trh/firmy/<firma>.md` (pro 5–10 nejzajímavějších, pravidlo programu)
Založ nástrojem Write:
```
# [Firma]
- Co dělá a pro koho: … (čísla jen ze zdroje, výroční zpráva nebo web, s odkazem)
- Koho hledá: aktuální inzeráty a role, s odkazem
- Jak pracují: zmínky o automatizaci, digitalizaci nebo AI (citace + odkaz), nebo „nenalezeno“
- Lidé: vedoucí týmů a nábor, jen veřejné pracovní údaje
- Co by tam šlo zlepšit s AI: 1–2 hypotézy, výslovně označené jako hypotéza
- Otázky do rozhovoru s někým odtamtud: …
- Zdroje s datem: …

## Doplnění
Nové doplnění s datem (rozhovor, pohovor, nový inzerát, návrh pro firmu) vkládá kouč těsně nad značku.
<!-- NOVY-ZAPIS -->
```

## Mapa regionu → `moje/trh/region.md` (jednou, pak jednou za měsíc, pravidlo programu)
1. Z `moje/profil.md` vezmi, kam má smysl dojíždět (minuty nebo obce) a jestli chce práci z domova. `ctenar`
   dostane jen místo a obor hledání.
2. Zdroje, v tomhle pořadí:

| Zdroj | Na co | Poznámka |
|---|---|---|
| Data Úřadu práce (její aplikace, verze 1, [aplikace-prace.md](aplikace-prace.md)) | počet volných míst podle okresu a profese k datu | Jen místa nahlášená Úřadu práce. Druhé číslo, když je potřeba: ona otevře jedno uložené hledání na portálu a řekne počet. Počty se překrývají; nesčítej je. Stránky s výsledky hledání na portálech `ctenar` nečte (některé to zakazují). |
| Weby firem (Kariéra, O nás, Novinky), weby obcí, regionální zprávy | kdo v okolí zaměstnává a co se u nich děje | Čte `ctenar`. |
| ARES: `ares.gov.cz` | základní údaje o firmě (registr ekonomických subjektů) | Stránka existuje (ověřeno 13. 12. 2026). |
| Veřejný rejstřík a Sbírka listin: `or.justice.cz` | výroční zprávy a účetní závěrky firem (čím firma žije, někdy počet zaměstnanců) | Stránka existuje (ověřeno 13. 12. 2026); ne každá firma tam listiny má. |
| Otevřená data MPSV: `data.mpsv.cz/portal` | údaje o uchazečích a volných místech | Volná místa denně, statistiky měsíčně (ověřeno 23. 12. 2026). Zpracovává je její aplikace ([aplikace-prace.md](aplikace-prace.md), Zdroje). |

3. Výsledek: zaměstnavatelé v dojezdu (cíl 15–30, pravidlo programu) a firmy, které nabízejí práci na dálku. Začni
   pěti, další přidávej v dalších sezeních. Do `region.md` zapiš i jeden počet volných míst pro každou roli
   k posouzení, k datu a s odkazem; bere ho výběr rolí (bod 2).

Založ nástrojem Write; při měsíční aktualizaci vlož nový oddíl s datem těsně nad značku, starý nemaž:
```
# Region
Nový oddíl s datem vkládá kouč těsně nad značku.

## RRRR-MM-DD
- Dojezd: … · Práce z domova: …
- Volná místa: [role] – [počet] k [datum], [odkaz] (jeden zdroj)
- Zaměstnavatelé v dojezdu: [firma] – [proč zajímavá] – [odkaz]
- Na dálku: …
<!-- NOVY-ODDIL -->
```

## Inzeráty → `moje/trh/inzeraty/RRRR-MM-DD-<firma>-<pozice>.md`
Zajímavý inzerát ulož: inzeráty mizí a potřebuješ je pro výběr rolí, profil (co se žádá), CV na míru a oponenty.
Inzerát z webu firmy čte `ctenar` a vrátí výtah, z portálu nebo LinkedInu text zkopíruje ona; ty ho uložíš nástrojem Write. Celý text, když ho chce, zkopíruje ona do chatu.
U pozice, která jde do databáze, se text ukládá vždycky a cesta patří do pole `inzerat`
([aplikace-prace.md](aplikace-prace.md)); u ostatních rozhoduje ona.
```
# [Pozice] · [Firma]
Odkaz: … · Uloženo: RRRR-MM-DD · Termín přihlášky: … (nebo „neuveden“)
## Úkoly
## Požadavky
## Podmínky (místo, úvazek, mzda, je-li uvedená)
```

## Porovnání s profilem
U firmy nebo inzerátu porovnej požadavky s doklady ze zmapování a portfolia: „požadavek → doklad / tvrzení / chybí“.
Co se dá zjistit přesně (dojezd, úvazek, mzda z inzerátu), rozhoduješ podle podmínek v `moje/profil.md` (Region
a podmínky), ne podle dojmu. Úsudek jen tam, co se změřit nedá (jak sedí zkušenost), a vždy s citací z inzerátu.
Jestli role drží hodnotu, posuzuj podle bodů 3 a 4 ve [vyber-roli.md](vyber-roli.md), ne slibem.

## Návrh pro firmu (1 strana)
Hypotéza o AI v kartě firmy jinak nikdy nevyjde ven. Návrh ji promění v doklad cíle programu: ukáže, že umí vést
zavádění AI, a dá rozhovoru s kontaktem věcný obsah.
- **Kdy:** po kartě firmy, nejlépe po rozhovoru s někým odtamtud; u 1–2 nejzajímavějších firem. Jedno sezení.
- **Obsah:** proces z inzerátu nebo z rozhovoru; co by v něm dělala AI; jak se ověří, že výsledek je správný; jak se
  změří před → po. Fakta o firmě jen s odkazem, zbytek označený jako hypotéza.
- **Kdo píše:** ona, podle svého zadání; AI udělá koncept, ona ho přepíše a ručí za něj. Level 3 (zadání
  s kritérii, skill `ai-cesta`).
- **Použití:** v rozhovoru s kontaktem, nebo jako příloha přihlášky.
- **Oponenti:** jako příloha přihlášky jde s CV a dopisem (oba, `sonnet`; [SKILL.md](SKILL.md), Dva oponenti). Jinak
  bez oponentů; fakta s odkazem a označené hypotézy zkontroluješ ty.
- **Zápis:** do karty firmy těsně nad značku `<!-- NOVY-ZAPIS -->` jako oddíl „Návrh (RRRR-MM-DD)“. Záznam dne
  `vystup`, `co`: „návrh pro firmu: [firma]“.

## Práce na dálku
V ČR obvykle z domova pracuje 6,6 % zaměstnaných (Eurostat 2025). Plán proto stav hlavně na firmách v dojezdu;
firmy na dálku ber jako druhou cestu a práci z domova nebo kratší úvazek vyjednávej až po nabídce.

## Před rozhovorem nebo pohovorem
Aktualizuj kartu firmy (co je nového, přečte `ctenar`; zápis nad značku). Nabídni Gemini Notebook (dřív
NotebookLM): nahraje web firmy, výroční zprávu a inzerát a poslechne si audio přehled (skill `vysvetli` ví, jak).

## Data
- **Karta firmy a mapa regionu: oba oponenti na `sonnet`** (tabulka v [SKILL.md](SKILL.md)); uložené inzeráty a řádky databáze ne,
  jsou to jen data. Co není ověřené a co je jen hypotéza, hlídáš ty.
- Záznam dne do `moje/data.js`: `vystup`, stopa `kariera`, třeba „5 firem s odkazy“.
