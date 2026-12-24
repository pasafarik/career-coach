// Tests of the points and streak calculation in the overview, of its texts and of the data templates. Run by build.py through node.
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const TEMPLATES = path.join(__dirname, "..", "coach", "program", "templates");
const html = fs.readFileSync(path.join(TEMPLATES, "overview-2.html"), "utf8");
const script = html.slice(html.lastIndexOf("<script>") + 8, html.lastIndexOf("</script>")); // overview-2 starts by closing the script with the data
const ctx = { module: { exports: {} } };
vm.runInNewContext(script, ctx);
const { compute, pointsByDay, TEXTS } = ctx.module.exports;

const errors = [];
const D0 = new Date(2026, 11, 14);
const day = (n) => { const d = new Date(D0); d.setDate(d.getDate() + n); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
const records = (days, depth = "output", hour = false) => days.map((i) => ({ date: day(i), depth, hour }));
const expect = (name, is, want) => { if (JSON.stringify(is) !== JSON.stringify(want)) errors.push(`${name}: is ${JSON.stringify(is)}, expected ${JSON.stringify(want)}`); };

// 7 days of 10 = 70 + milestone 50; day 7 missed (nothing); day 8 = 10; days 9, 10 missed = -20 and streak 0; days 11, 12 = 20
let r = compute({ records: records([0, 1, 2, 3, 4, 5, 6, 8, 11, 12]), jumps: [] }, day(12));
expect("streak and penalty", [r.total, r.streak, r.longest, r.penalties], [130, 2, 8, 1]);
r = compute({ records: records([0, 10]), jumps: [] }, day(10));
expect("a long gap = one penalty", [r.total, r.penalties], [0, 1]);
r = compute({ records: records([0, 3]), jumps: [] }, day(6));
expect("points never below zero", r.total >= 0, true);
expect("deepest work of the day", pointsByDay({ records: [{ date: day(0), depth: "talk", hour: true }, { date: day(0), depth: "build" }] })[day(0)], 20);
expect("hour x2", pointsByDay({ records: records([0], "output", true) })[day(0)], 20);
expect("talk without x2", pointsByDay({ records: records([0], "talk", true) })[day(0)], 5);
r = compute({ records: records([0]), jumps: [] }, day(1));
expect("today is not a missed day", [r.total, r.penalties], [10, 0]);
r = compute({ records: [], jumps: [{ date: day(0), type: "level", what: "L2" }] }, day(0));
expect("jump +100", r.total, 100);

// every language has the same keys, 12 levels and 7 weekdays
const keys = (o) => Object.keys(o).sort().join(",");
Object.keys(TEXTS).forEach((l) => {
  expect(`texts ${l}: keys`, keys(TEXTS[l]), keys(TEXTS.en));
  ["levelStatus", "projectStatus", "dimensionNames"].forEach((k) => expect(`texts ${l}: ${k}`, keys(TEXTS[l][k]), keys(TEXTS.en[k])));
  expect(`texts ${l}: lists`, [TEXTS[l].levels.length, TEXTS[l].weekdays.length], [12, 7]);
});

const load = (js, name) => { const c = {}; vm.runInNewContext(js.slice(js.indexOf("const " + name)).replace("const " + name, "this." + name), c); return c[name]; };
fs.readdirSync(TEMPLATES).filter((f) => fs.statSync(path.join(TEMPLATES, f)).isDirectory()).forEach((lang) => {
  const dataJs = fs.readFileSync(path.join(TEMPLATES, lang, "my", "data.js"), "utf8");
  const data = load(dataJs, "DATA");
  expect(`${lang}: data template`, Object.keys(data).sort().join(","), "career,dimensions,evaluation,gate,goal,jumps,lang,levels,minutes,phase2_from,projects,records,started,version_check,weekly_plan,why_it_fails");
  expect(`${lang}: language`, data.lang, lang);
  expect(`${lang}: dimensions`, Object.keys(data.dimensions).sort().join(","), keys(TEXTS.en.dimensionNames));
  // records inserted above the markers as CLAUDE.md says
  const d = load(dataJs.replace(/\/\*NEW-RECORD\*\/(?=\s*\])/, '{ "date": "2026-12-14", "depth": "output", "what": "test", "track": "career", "hour": false },\n    /*NEW-RECORD*/')
    .replace(/\/\*LEVELS\*\/(?=\s*\})/, '"2": { "status": "proven", "date": "2026-12-14", "used": "2026-12-14" },\n    /*LEVELS*/')
    .replace(/\/\*NEW-PROJECT\*\/(?=\s*\])/, '{ "name": "Sorting invoices", "level": 3, "ceiling": 6, "status": "published", "where": "LinkedIn, website" },\n    /*NEW-PROJECT*/'), "DATA");
  expect(`${lang}: inserted records`, [d.records.length, d.levels["2"].status, d.projects[0].status], [1, "proven", "published"]);
  // jobs database: the template and records inserted by the pattern in the file
  const jobsJs = fs.readFileSync(path.join(TEMPLATES, lang, "my", "jobs", "database.js"), "utf8");
  const one = (re) => jobsJs.match(re)[1].replace(/\n\s+/g, " ");
  const j = load(jobsJs.replace(/\/\*NEW-CRITERION\*\/(?=\s*\])/, one(/Criterion: (\{.*?\}),/) + ",\n/*NEW-CRITERION*/")
    .replace(/\/\*NEW-COMPANY\*\/(?=\s*\])/, one(/Company:\s*(\{[\s\S]*?"date": "" \}),/) + ",\n/*NEW-COMPANY*/")
    .replace(/\/\*NEW-POSITION\*\/(?=\s*\])/, one(/Position:\s*(\{[\s\S]*?"from_interview": "" \}),/) + ",\n/*NEW-POSITION*/"), "JOBS");
  expect(`${lang}: jobs database`, [j.criteria.length, j.companies.length, j.positions.length, j.positions[0].label, j.positions[0].status], [1, 1, 1, "unsure", "new"]);
});

if (errors.length) { console.log("TESTS FAILED:\n  - " + errors.join("\n  - ")); process.exit(1); }
console.log("overview tests: all passed");
