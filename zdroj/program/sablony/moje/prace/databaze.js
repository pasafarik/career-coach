/* Databáze firem a pozic (čistý JavaScript). Zapisuje kouč a její aplikace; pravidla: skill kariera, aplikace-prace.md.
   Text bez rovných uvozovek a bez zpětného lomítka, na jednom řádku. Každý záznam končí čárkou. Datum RRRR-MM-DD.
   Kritérium: { "nazev": "dojezd", "vaha": 3, "co_je_dobre": "do 40 minut" },        váha 1 až 3
   Firma:     { "id": "", "nazev": "", "ico": "", "web": "", "obor": "", "sidlo": "", "co_dela": "",
                "zdroj": "", "datum": "" },
   Pozice:    { "id": "", "firma": "", "nazev": "", "role": "", "odkaz": "", "inzerat": "", "zdroj": "", "nalezeno": "", "misto": "", "mzda": "",
                "co_dela": "", "ai_pomaha": "", "ai_prevezme": "", "oznaceni": "nevim", "proc": "", "stav": "nova",
                "termin": "", "prihlaseno": "", "dalsi_krok": "", "znamky": {}, "z_pohovoru": "" },
   oznaceni: chci, trenink, nevim, ne
   stav:     nova, priprava, prihlaska, pohovor, nabidka, prijato, odmitnuto (řekla ne firma), odstoupila (řekla ne ona),
             bez_odpovedi (ticho i po připomínce), stazeno (inzerát zmizel). Stav se nikdy nevrací zpátky.
   role:     která z jejích rolí (moje/trh/role.md) · inzerat: cesta k uloženému textu · termin: do kdy se přihlásit
   prihlaseno: datum odeslání přihlášky, jinak prázdné
   znamky:   { "dojezd": { "znamka": 3, "proc": "35 minut vlakem; pohovor 12. 3. 2027" } }  znamka 0 až 3, v proc fakt, zdroj
             a datum; co se neví, chybí (= otázka na pohovor)
   Odhad (co asi dělají) začíná slovem odhad; po pohovoru se přepíše tím, co zjistila z první ruky. */
const PRACE = {
  "kriteria": [
    /*NOVE-KRITERIUM*/
  ],
  "firmy": [
    /*NOVA-FIRMA*/
  ],
  "pozice": [
    /*NOVA-POZICE*/
  ]
};
