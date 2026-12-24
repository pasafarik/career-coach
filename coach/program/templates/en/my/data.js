/* Data of the career coach (plain JavaScript; .js so the app doesn't open it as an empty page). The coach writes here by CLAUDE.md (Data and overview); the overview calculates points and the streak from it.
   Dates are YYYY-MM-DD. A new day's record goes right above the marker NEW-RECORD, a new jump above NEW-JUMP, a new level above LEVELS, a new project above NEW-PROJECT. Every record ends with a comma.
   "lang" = language of the overview (cs, en). For another language keep its code and put the translated texts into "texts": { "title": "…" } with the keys of TEXTS in overview-2.html. */
const DATA = {
  "lang": "en",
  "goal": "",
  "started": "",
  "weekly_plan": "",
  "why_it_fails": "",
  "version_check": "",
  "phase2_from": "",
  "gate": "",
  "evaluation": "",
  "minutes": 0,
  "career": { "conversations": 0, "applications": 0, "interviews": 0 },
  "dimensions": {
    "judgment": null,
    "safety": null,
    "autonomy": null,
    "breadth": null,
    "measurement": null,
    "sharing": null,
    "without_ai": null,
    "cost": null,
    "taste": null,
    "trajectory": null,
  },
  "projects": [
    /*NEW-PROJECT*/
  ],
  "levels": {
    /*LEVELS*/
  },
  "jumps": [
    /*NEW-JUMP*/
  ],
  "records": [
    /*NEW-RECORD*/
  ]
};
