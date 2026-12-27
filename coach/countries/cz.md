# Czech Republic (cz)

Facts valid only here, with a source and a date. Skills refer to the sections by topic. Czech names in brackets are what the user will see.

## Crisis lines (`career/search-plan.md`, Rejection and silence; `CLAUDE.md`, Boundaries)
116 123 (first psychological help line); 112 when life is in danger.

## Open vacancy data for the job-search app (`career/job-app.md`, Sources 1; `ai-path/levels.md` and `exercises.md`, level 6; `ai-path/ai-first.md`; `career/choosing-roles.md`; `career/ai-first-examples.md`, task 11)
Vacancies of the Labour Office (Úřad práce), the whole Czech Republic, published by the Ministry of Labour and Social Affairs (MPSV). No restrictions on use,
the file is updated daily. Verified 23 December 2026: `https://data.mpsv.cz/od/soubory/volna-mista/volna-mista.json` (description:
data.mpsv.cz/web/data/volna-mista-za-celou-cr; portal https://data.mpsv.cz/portal, 13 December 2026, according to
https://csu.gov.cz/registrovana-nezamestnanost-a-volna-pracovni-mista-mpsv).
- **Size:** about 180 MB; say so before the download. On 23 December 2026 it held 38 909 records (counted by code).
- **Reading by line:** a record starts with the line `    {` and ends with the line `    }` (four spaces); only then is that single record converted from JSON.
  First find the code of the district in the text of the record and convert only the records that have it (and count those without a district); on a Mac it
  takes a few seconds, on Windows even minutes.
- **Useful fields:** `pozadovanaProfese.cs` (title), `profeseCzIsco.id` (occupation, CZ-ISCO), `mesicniMzdaOd`, `mesicniMzdaDo` (pay from, to),
  `zamestnavatel.nazev` and `.ico` (employer: name, registration number), `upresnujiciInformace.cs` (text), `urlAdresa` (link; only a small part have it),
  `datumVlozeni` (date inserted), `portalId`.
- **Pay, careful:** when `typMzdy.id` is `TypMzdy/hod`, it is a rate per hour, even though the fields are called monthly. Into `pay` always with the unit: "170
  Kč/hod", "32 000 Kč/měs".
- **Without `urlAdresa`** leave `link` empty and write into `source`: "Úřad práce, č. <portalId>, staženo <date>".
- **District (okres):** `mistoVykonuPrace.pracoviste[].adresa.okres.id` or `mistoVykonuPrace.okresy[].id`; the codes of districts are in
  `https://data.mpsv.cz/od/soubory/ciselniky/okresy.json`. Read it only inside `mistoVykonuPrace` (a district is also in the contact address). About a quarter
  of the vacancies have no district, mainly those given only by municipality: for them look for the name of a municipality within the user's commute, and show
  the number of unassigned ones on the page. Prague has two codes in the data, 3100 and 9999.
- **What isn't there:** only vacancies reported to the Labour Office, mostly manual and service jobs; clerical ones (CZ-ISCO 4) were about 4 %. That's why
  version 2 of the app. Remind the user of it whenever you use the count; the counts overlap with the portals, don't add them up.
- **Personal data:** the name, phone and e-mail of the contact are in the block `prvniKontaktSeZamestnavatelem` and sometimes also in the text: the code leaves
  the block out, delete them from the text; they don't belong in the database or in printouts.
- Statistics on job seekers and vacancies are on the same portal, monthly (`career/market-and-companies.md`, Region map).

## Job portals (`career/job-app.md`, Sources 3; `CLAUDE.md`, Reading the web)
Verified 23 December 2026. Jobs.cz, Prace.cz: don't download or read them by code or by an agent. Prace.cz excludes automated access to its search pages in
robots.txt; the terms of Jobs.cz on this were not found. Instead a saved search with an e-mail alert, and the user copies the text.

## Company register (`career/job-app.md`, Sources 4; `career/market-and-companies.md`, Region map)
ARES, free of charge, verified 23 December 2026: `https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/<IČO>` returns the name and registered
office, `…/ekonomicke-subjekty-res/<IČO>` the industries (CZ-NACE). IČO = the registration number (`registration_no` in the database). Pause between queries;
don't repeat the same query, save the result. For people: `ares.gov.cz` (verified 13 December 2026).

## Annual reports of companies (`career/market-and-companies.md`, Region map; `career/ai-first-examples.md`, task 7)
Public register and Collection of Documents (Veřejný rejstřík a Sbírka listin), `or.justice.cz` (verified 13 December 2026; not every company has documents
there). Annual reports and financial statements say what the company lives on, sometimes the number of employees. `web-reader` summarizes the report; the user
verifies two numbers in the source.

## Pay by occupation and region (`career/SKILL.md`; `career/choosing-roles.md`; `career/mock-interview.md`, Pay; `career/ai-first-examples.md`, task 12)
The official pay statistics are ISPV of the MPSV, by occupation and region (kraj). Regional tables come out once a year in the publication Regionální
statistika ceny práce; `mpsv.gov.cz`, checked 13 December 2026. Direct link: `https://www.ispv.cz/vysledky.html`, Regionální statistika ceny
práce → the region → the table with gross monthly pay by occupation (the page verified 27 December 2026). A new role such as an AI coordinator has no
row of its own: take two similar occupations. `web-reader` pulls the rows for the target occupations from the table for the user's region;
the user verifies two numbers in the original document. Always with a link and a date, never by gender.

## AI and jobs (`career/SKILL.md`; `career/roles-up-close.md`, What we know about it)
Czech National Bank (ČNB) 2026: about a quarter of tasks overlap with AI. Like the ILO 2025, it measures how many tasks overlap with AI, not job loss. No
source can say with evidence which occupations will resist AI. Say it only if they ask.

## What a role consists of (`career/roles-up-close.md`, Steps, point 1)
The National System of Occupations (Národní soustava povolání, nsp.cz): in Czech, with a list of activities; some cards are several years old. Read by the
`web-reader` agent.

## Working from home and part-time (`career/mapping.md`, 06; `career/market-and-companies.md`, Remote work; `career/interviews.md`, Negotiation)
6.6 % of employed people usually work from home, and 13.1 % of women work part-time, less than in the EU (28.2 %) (Eurostat 2025). That is few: build the plan
mainly on companies within commuting distance and negotiate working from home or shorter hours only after an offer. Say it only if the user is counting on
working from home.

## Looking for work through people they know (`career/approaching-contacts.md`)
Unemployed people most often look for work through people they know (87.7 % in 2020, Eurostat). It is a route people use, not proof that it led to being hired.
Only for you; don't say it unless the user asks.

## Recording a job interview (`career/interviews.md`, Recording)
- Saying that they are recording is fine, and then there is no problem.
- Not mentioning it is unclear: courts as a rule don't treat work calls as private, but the Constitutional Court (Ústavní soud) called the secret recording of
  a private conversation a gross interference. We found no decision directly about a job interview.
- With someone from Germany record only with consent; there it is a criminal offense.
- Don't say they must announce it, and don't lead them to hide it. They decide.

## Retraining (`career/strengths-and-weaknesses.md`, point 4)
Czech retraining (rekvalifikace) has no evaluation of its causal effect (MPSV 2024). Paid retraining is a big decision: both opponents and at least one
counter-argument from the coach.

## Where to send the user for advice (`CLAUDE.md`, Boundaries)
Contract, dismissal, housing, benefits, taxes and debts: the Labour Office (Úřad práce), a lawyer, a citizens' advice bureau (občanská poradna; the nearest one:
`https://www.obcanskeporadny.cz/poradny/`). Severance pay (odstupné) after a notice and after an agreement: `https://ppropo.mpsv.cz/vi223odstupne`, a guide of the
MPSV. Both verified 27 December 2026.

## Personal number that never goes public (`career/own-website.md`, 2. Content)
The national ID number is the `rodné číslo`.
