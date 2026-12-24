/* Data kariérního kouče (čistý JavaScript; .js, aby ho aplikace neotevírala jako prázdnou stránku). Zapisuje sem kouč podle CLAUDE.md (oddíl Data a přehled); přehled z nich počítá body a sérii.
   Data ve tvaru RRRR-MM-DD. Nový záznam dne patří těsně nad značku NOVY-ZAZNAM, nový skok nad NOVY-SKOK,
   nový level nad LEVELY, nový projekt nad NOVY-PROJEKT. Každý záznam končí čárkou. */
const DATA = {
  "cil": "",
  "zacatek": "",
  "tydenni_plan": "",
  "proc_to_nevyjde": "",
  "kontrola_verze": "",
  "faze2_od": "",
  "brana": "",
  "vyhodnoceni": "",
  "minuty": 0,
  "kariera": { "rozhovory": 0, "prihlasky": 0, "pohovory": 0 },
  "dimenze": {
    "Úsudek": null,
    "Bezpečnost": null,
    "Kalibrace autonomie": null,
    "Šíře": null,
    "Měření": null,
    "Sdílení": null,
    "Umím i bez AI": null,
    "Náklady": null,
    "Vkus": null,
    "Trajektorie": null,
  },
  "projekty": [
    /*NOVY-PROJEKT*/
  ],
  "levely": {
    /*LEVELY*/
  },
  "skoky": [
    /*NOVY-SKOK*/
  ],
  "zaznamy": [
    /*NOVY-ZAZNAM*/
  ]
};
