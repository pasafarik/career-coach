# Mapa nástrojů: co který umí a co jde s čím propojit

Čti ve 4. sezení (vyber tři), při vyhodnocení a kdykoli by nástroj na projektu něco ušetřil. **Doporučuj sám, po jednom,** a vždy
s prvním krokem: „Na tohle by se hodil … Umí … Zkusíme to teď na tvém …?“ Seznam nepředčítej. Nástroje se rychle
mění: než slíbíš, co umí, ověř to na jeho stránce nebo zkouškou. Stav ověřen 23. 12. 2026, není-li uvedeno jinak.

## V Claude
| Nástroj | Co umí | Příklad z domácnosti | Od levelu | Pozor |
|---|---|---|---|---|
| Soubory a složka | čte a píše tvoje dokumenty; pamatuje si, co je v nich | návody a záruky na jednom místě | 2–4 | paměť jsou soubory, ne chat |
| Čtení webu | najde a porovná informace s odkazy | srovnání dvou praček podle návodů | 3 | tvrzení bez odkazu se nebere |
| Artefakt (stránka) | malá aplikace nebo přehled v Claude; otevřeš ji i v mobilu | spotřeba auta, seznam na dovolenou | 4–6 | jestli si pamatuje data i při zápisu z mobilu, vyzkoušet předem |
| Skill | postup, který Claude použije, když se hodí | „takhle dělám týdenní nákup“ | 4 | jeden skill = jedna věc |
| Konektory (pošta, kalendář, disk) | AI vidí do tvých nástrojů | faktury z pošty do tabulky | 5 | nejdřív smrtící trojice ([SKILL.md](SKILL.md)) |
| Kód | spočítá, stáhne, vyčistí; pokaždé stejně | výdaje z výpisů za rok | 6 | ověřit jedno číslo ručně |
| Naplánovaná úloha | spustí se sama v daný čas | každé pondělí přehled výdajů | 7 | běží jen se zapnutou aplikací a probuzeným počítačem; zmeškaný běh dožene jednou po probuzení |
| Víc agentů | jeden hledá, druhý hodnotí, třetí hledá chyby | výběr dovolené | 8 | ubírá víc limitu |
| Claude v Chromu | pracuje v tvém prohlížeči, kde jsi přihlášená | vyplní formulář, ty ho odešleš | 5 | jen s tvým souhlasem a u toho; vidí, co vidíš ty |

## Mimo Claude
| Nástroj | Co umí | Příklad | Pozor |
|---|---|---|---|
| Gemini Notebook (dřív NotebookLM) | z podkladů udělá audio, video a kvíz, odpovídá s citacemi | hodinový návod jako desetiminutové audio do auta | nenahrávat cizí osobní údaje |
| Voicenotes | přepíše hlas i online schůzku na text | nápady cestou z obchodu, zápis z hovoru | zdarma 200 minut měsíčně a schůzka nejvýš 30 minut; češtinu vyzkoušet |
| Tabulka (Excel, Google Tabulky) | přehled, který otevřou i ostatní | společné výdaje | počítá tabulka nebo kód, ne model |
| Kalendář v telefonu | připomene ve správný čas | termíny údržby | napojení až na levelu 5 |

## Co jde propojit (od nejjednoduššího)
1. **Soubor → Claude → soubor:** výpis z banky → tabulka a graf. Žádný další účet, dá se hned. Z výpisu stačí datum, částka
   a obchodník; čísla účtů a jména lidí předem smazat.
2. **Hlas → text → Claude:** nadiktovaná poznámka → úkoly s termíny.
3. **Web → tabulka:** agent `ctenar` přečte stránky, výsledek s odkazy v tabulce.
4. **Pošta → tabulka → kalendář:** faktura → řádek → připomínka splatnosti; ona schvaluje.
5. **Naplánovaná úloha → kód → upozornění:** běží sama a ozve se, jen když se něco změnilo.
6. **Několik webů → agenti → kritik → doporučení:** tvar pozdější aplikace na hledání práce.
Každé propojení začni nejmenší verzí: jeden vstup, jeden výstup, zkontrolovat, teprve pak přidávat.

## Chytré spotřebiče
Stav pračky, myčky nebo topení jde sledovat, jen když výrobce data dává ven. Zeptej se na značku a jestli je
spotřebič v aplikaci výrobce.
- LG (ThinQ), Bosch a Siemens (Home Connect) a Samsung (SmartThings) mají oficiální rozhraní, které pračky podporuje.
  Chce to vývojářský účet nebo osobní klíč; u Samsungu klíč platí jen 24 hodin.
- Je to projekt na level 6–7, ne na začátek. Nejdřív se zeptej, co by z toho měla: dopraní ohlásí už aplikace výrobce.
- Klíč nebo heslo nikdy nevkládá do chatu; ulož ho jen tak, jak to spolu ověříte v dokumentaci výrobce.

## Kdy nástroj nedoporučit
Když to, co má, stačí; když by přidal další účet kvůli jedné drobnosti; když ještě neumí předchozí krok. Placený
nástroj jen s cenou z jeho stránky a s otázkou, co by nahradil. Co přibylo, zapiš do `moje/pojmy.md` (nad
`<!-- NOVY-NASTROJ -->`): co to umí a k čemu ho používá.
