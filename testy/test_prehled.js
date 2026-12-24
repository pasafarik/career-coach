// Testy výpočtu bodů a série v přehledu (program/sablony/prehled-2.html). Spouští build.py přes node.
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const ZDROJ = path.join(__dirname, "..", "zdroj", "program", "sablony");
const html = fs.readFileSync(path.join(ZDROJ, "prehled-2.html"), "utf8");
const skript = html.slice(html.lastIndexOf("<script>") + 8, html.lastIndexOf("</script>"));  // prehled-2 začíná zavřením skriptu s daty
const ctx = { module: { exports: {} } };
vm.runInNewContext(skript, ctx);
const { spocitej, bodyPoDnech } = ctx.module.exports;

const chyby = [];
const D0 = new Date(2026, 11, 14);
const den = (n) => { const d = new Date(D0); d.setDate(d.getDate() + n); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
const zaznamy = (dny, hloubka = "vystup", hodina = false) => dny.map((i) => ({ datum: den(i), hloubka, hodina }));
const ocekavej = (nazev, je, cekam) => { if (JSON.stringify(je) !== JSON.stringify(cekam)) chyby.push(`${nazev}: je ${JSON.stringify(je)}, čekám ${JSON.stringify(cekam)}`); };

// 7 dní po 10 = 70 + milník 50; den 7 vynechán (nic); den 8 = 10; dny 9, 10 vynechány = −20 a série 0; dny 11, 12 = 20
let r = spocitej({ zaznamy: zaznamy([0, 1, 2, 3, 4, 5, 6, 8, 11, 12]), skoky: [] }, den(12));
ocekavej("série a srážka", [r.celkem, r.serie, r.nejdelsi, r.srazky], [130, 2, 8, 1]);
r = spocitej({ zaznamy: zaznamy([0, 10]), skoky: [] }, den(10));
ocekavej("dlouhá mezera = jedna srážka", [r.celkem, r.srazky], [0, 1]);
r = spocitej({ zaznamy: zaznamy([0, 3]), skoky: [] }, den(6));
ocekavej("body ne pod nulu", r.celkem >= 0, true);
ocekavej("nejhlubší práce za den", bodyPoDnech({ zaznamy: [{ datum: den(0), hloubka: "povidani", hodina: true }, { datum: den(0), hloubka: "stavba" }] })[den(0)], 20);
ocekavej("hodina ×2", bodyPoDnech({ zaznamy: zaznamy([0], "vystup", true) })[den(0)], 20);
ocekavej("povídání bez ×2", bodyPoDnech({ zaznamy: zaznamy([0], "povidani", true) })[den(0)], 5);
r = spocitej({ zaznamy: zaznamy([0]), skoky: [] }, den(1));
ocekavej("dnešek se nepočítá jako vynechaný", [r.celkem, r.srazky], [10, 0]);
r = spocitej({ zaznamy: [], skoky: [{ datum: den(0), typ: "level", co: "L2" }] }, den(0));
ocekavej("skok +100", r.celkem, 100);

// šablona dat se dá načíst jako JavaScript (čárky, značky)
const dataJs = fs.readFileSync(path.join(ZDROJ, "moje", "data.js"), "utf8");  // čistý JavaScript
const dctx = {};
vm.runInNewContext(dataJs.replace("const DATA", "this.DATA") + "\n", dctx);
ocekavej("šablona dat", Object.keys(dctx.DATA).sort().join(","), "brana,cil,dimenze,faze2_od,kariera,kontrola_verze,levely,minuty,proc_to_nevyjde,projekty,skoky,tydenni_plan,vyhodnoceni,zacatek,zaznamy");
// záznam vložený nad značku podle návodu v CLAUDE.md
const vlozeno = dataJs.replace("/*NOVY-ZAZNAM*/", '{ "datum": "2026-12-14", "hloubka": "vystup", "co": "test", "stopa": "kariera", "hodina": false },\n    /*NOVY-ZAZNAM*/')
  .replace("/*LEVELY*/", '"2": { "stav": "prokazano", "datum": "2026-12-14", "pouzito": "2026-12-14" },\n    /*LEVELY*/')
  .replace("/*NOVY-PROJEKT*/", '{ "nazev": "Třídění faktur", "level": 3, "strop": 6, "stav": "zverejneny", "kde": "LinkedIn, web" },\n    /*NOVY-PROJEKT*/');
const v = {};
vm.runInNewContext(vlozeno.replace("const DATA", "this.DATA"), v);
ocekavej("vložený záznam", [v.DATA.zaznamy.length, v.DATA.levely["2"].stav, v.DATA.projekty[0].stav], [1, "prokazano", "zverejneny"]);

// databáze prací: šablona i záznamy vložené nad značky podle návodu v souboru
const praceJs = fs.readFileSync(path.join(ZDROJ, "moje", "prace", "databaze.js"), "utf8");
const vzor = (nazev) => praceJs.match(new RegExp(nazev + ":\\s*(\\{[\\s\\S]*?\\}),(?=\\s|$)"))[1].replace(/\n\s+/g, " ");
const bezKomentare = praceJs.slice(praceJs.indexOf("const PRACE"));
const p2 = {};
vm.runInNewContext(bezKomentare.replace("const PRACE", "this.PRACE")
  .replace("/*NOVE-KRITERIUM*/", vzor("Kritérium") + ",\n/*NOVE-KRITERIUM*/")
  .replace("/*NOVA-FIRMA*/", vzor("Firma") + ",\n/*NOVA-FIRMA*/")
  .replace("/*NOVA-POZICE*/", praceJs.match(/Pozice:\s*(\{[\s\S]*?"z_pohovoru": "" \}),/)[1].replace(/\n\s+/g, " ") + ",\n/*NOVA-POZICE*/"), p2);
ocekavej("databáze prací", [p2.PRACE.kriteria.length, p2.PRACE.firmy.length, p2.PRACE.pozice.length, p2.PRACE.pozice[0].oznaceni, p2.PRACE.pozice[0].stav], [1, 1, 1, "nevim", "nova"]);

if (chyby.length) { console.log("TESTY SELHALY:\n  - " + chyby.join("\n  - ")); process.exit(1); }
console.log("testy přehledu: vše prošlo");
