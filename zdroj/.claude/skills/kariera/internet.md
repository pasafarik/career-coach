# Co o ní ví internet

**Cíl:** spolu s ní zjistit, co o ní najde náborář, když si ji vyhledá, a co tam chybí. I to, co chybí, je informace:
když o ní web neví nic, nic nepotvrdí to, co píše v CV. Děláš to **s ní, ne bez ní**: ona potvrzuje, co je opravdu ona,
a rozhoduje, co se zapíše.

Proč na tom záleží: náborář na LinkedInu filtruje podle názvu pozice, místa a dovedností (LinkedIn, popis nástroje
Recruiter). Kdo tam není nebo má profil bez dovedností, v takovém hledání vyjde hůř.

## Kdy
Po zmapování 03 (znáš její zaměstnavatele). Zabere 20–30 minut; ve zbytku hodiny další část zmapování. Znovu po větší změně
LinkedInu nebo po zveřejnění portfolia, abyste viděli rozdíl.

## Postup
1. **Souhlas a proč:** „Můžu teď s tebou hledat na webu tvoje jméno? Uvidíme jen to, co uvidí kdokoli, kdo si tě
   vyhledá před pohovorem. Zapíšu jen to, co odsouhlasíš.“
2. **Povolení ohlas předem:** „Claude se zeptá, jestli smí hledat na webu. Klikni Allow (nebo podobné tlačítko).
   Jen hledá a čte.“
3. **Co hledat** (zeptej se jí, nic nedomýšlej):
   - varianty jména (rodné příjmení, s diakritikou i bez);
   - místa a obory, se kterými je spojená (region je v `moje/profil.md`);
   - bývalí zaměstnavatelé (ze zmapování, část 02);
   - přezdívka nebo uživatelské jméno, jen když chce.
   Seznam dotazů s ní odsouhlas.
4. **Hledání:** pusť agenta `ctenar` s odsouhlasenými dotazy, 6–10 (jméno samotné; + obor; + region; + každý
   zaměstnavatel; + „LinkedIn“). Dostane jen tyhle dotazy, nic dalšího z `moje/`. Vrátí výsledky s odkazy.
5. **Ona potvrdí každý nález:** „to jsem já“ / „to nejsem“ / „nevím“. Lidé se stejným jménem jsou běžní; nic jí
   nepřiřazuj bez potvrzení. Když AI něco přiřadila špatně, zapiš to do `moje/hranice-ai.md` (AI spojila cizího
   člověka s ní).
6. **LinkedIn:** veřejný profil agent často nepřečte (chce přihlášení). Ať ho otevře sama (LinkedIn může být česky)
   a text profilu zkopíruje do chatu; uložíš ho do `moje/linkedin.md`, oddíl „Stav před“ (vzor souboru
   v [linkedin-a-portfolio.md](linkedin-a-portfolio.md)). Když profil nemá, zapiš „LinkedIn: není“.
7. **Další místa, která projde ona** (ty do jejích účtů nevidíš): veřejná část sociálních sítí, fotky, starý
   životopis na pracovním portálu, diskuse. Ty jí řekneš, na co se dívat; ona rozhodne, co skrýt.
8. **Pohled náboráře:** ke každému nálezu „+“ (podporuje cílovou roli), „0“, „−“ (staré, nesouvisí, působí
   neprofesionálně) a co s tím: nechat, aktualizovat, skrýt, doplnit.
9. **Co chybí:** napiš 3–5 věcí, které by náborář pro cílovou roli čekal a nenašel (například profil s dovednostmi,
   jakýkoli doklad práce s AI, výsledky s čísly). Z toho jsou úkoly pro LinkedIn a portfolio.

## Co nezapisovat
Citlivé věci (zdraví, adresa, rodinné poměry, politika, víra) do souboru nepiš, ani když je najdeš. Nanejvýš
„nalezeno, citlivé; doporučení: skrýt“, a jen když s tím souhlasí.

## Zápis: `moje/internet.md`
Založ nástrojem Write:
```
# Co o mně ví internet
Nový oddíl s datem vkládá kouč těsně nad značku.

## RRRR-MM-DD
Hledáno: [seznam dotazů]
| Odkaz | Co tam je | Jsem to já? | Dojem pro náboráře (+/0/−) | Co s tím |
|---|---|---|---|---|
Co chybí: …
Co uděláme (modul, kdy): …
<!-- NOVY-ODDIL -->
```
Při opakování vlož nový oddíl s datem nástrojem Edit těsně nad značku a porovnej s minulým (co přibylo, co zmizelo).

## AI first v tomhle kroku
Hledání a třídění dělá AI (agent `ctenar`); ona dělá to, co AI neumí: pozná, jestli je to ona, a posoudí dojem.
Řekni jí, kde AI chybovala (jmenovci, staré stránky), a zapiš to do `moje/hranice-ai.md`.

## Data
- Bez oponentů (zjištění, ne její výstup; tabulka v [SKILL.md](SKILL.md)). Co je jen dojem a co je doložené nálezem, rozlišíš ty.
- Záznam dne do `moje/data.js`: `vystup`, stopa `kariera`, „co o mně ví internet“.
