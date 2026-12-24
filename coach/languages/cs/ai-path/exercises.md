# ai-path/exercises.md: schválené české věty

### L1 → L2: a second round and feedback
- demo of the second round: „Tohle je moc dlouhé a chybí v tom X. Zkrať na tři věty a doplň X.“
- hints: „Co ti na odpovědi vadí? Řekni to AI jednou větou.“ → „Řekla jsi jí, pro koho to je a v jaké podobě to chceš?“

### L3: a whole task with a brief
- template, goal: „Cíl a proč:“
- template, source material: „Podklady (co máš k dispozici):“
- template, output: „Výstup (forma, délka, jazyk):“
- template, limits: „Omezení (co nesmíš, třeba vymýšlet údaje, které nejsou v podkladech):“
- template, done: „Hotovo je, když (kritéria):“
- template, check: „Než odevzdáš, zkontroluj:“
- hint: „Podle čeho poznáš, že je hotovo?“

### L4: lasting context
- hints: „Co AI vysvětluješ pořád znovu?“ → „Které pravidlo by zabránilo poslední špatné odpovědi?“

### L5: AI acts in their tools
- demo, sample brief: „Najdi e-maily ze školy (nebo od úřadů, z e-shopů) za posledních 30 dní a dej je do tabulky: od koho, o co jde, další krok, termín.“
- calendar, sample brief: „Co mám příští týden, co koliduje, kde chybí čas na cestu?“

### L6: code does what has to be exact
- hints: „Co musí být přesně?“ → „Jak bys poznala, že je výsledek špatně?“

### L7: it runs without them
- failure in the log: „SELHALO: proč“
- hints: „Kde si pamatuje, co už viděla?“ → „Co když zdroj nefunguje?“ → „Jak se o selhání dozvíš?“

### L8: a team of agents with a critic
- hints: „Podle čeho kritik zamítá?“ → „Co když všichni souhlasí?“

## Iteration trail: how to get it (L2 and wherever the evidence wants a trail)
- title of the file: „Stopa iterací: <výstup>“
- section at the end: „Co jsem změnila a proč“

## Evidence template: `my/evidence/level-<N>.md`
- title: „Důkaz levelu <N>: <název věci>“
- date: „Datum:“
- the thing: „Věc a kde je (soubor, složka, odkaz):“
- criteria: „Kritéria levelu (řádek Evidence z levels.md) → splněno / chybí:“
- used: „Použito (kolikrát, naposledy kdy):“
- section, explained without AI: „Vysvětli bez AI (její slova, nadiktovaná)“
- what it does: „Co věc dělá:“
- why this way: „Proč takhle:“
- where it can fail: „Kde může selhat:“
- answers: „Odpovědi na dvě otázky kouče:“
- section, a piece on their own: „Kus sama (bez AI)“
- what they did: „Co udělala a s jakým výsledkem:“
- section, how it was made: „Jak to vznikalo (píše kouč)“
- based on: „Podklady (uložené konverzace v my/projects/L<N>/, deník, my/ai-limits.md):“
- iterations: „Kolikrát výsledek vrátila s připomínkou:“
- questioned: „Co zpochybnila:“
- verified: „Co ověřila a jak:“
- what AI got wrong: „Co AI pokazila (odkaz do my/ai-limits.md):“
- section, impact: „Dopad v číslech“
- before: „Předtím (jak změřeno):“
- after: „Teď, včetně zadání a kontroly (jak změřeno):“
- no number: „Když číslo nejde: proč, a co by měřila ve skutečné práci:“
- section, safety: „Bezpečnost (od L5)“
- what was cut off: „Data / cizí obsah / odeslání → co jsme odstřihli:“
- section, opponents: „Oponenti (datum, model sonnet)“
- recruiter's objection: „Nejsilnější námitka náboráře:“
- opponent's objection: „Nejsilnější námitka oponenta:“
- fixed: „Co jsme opravili:“
- not fixed: „Co neopravila a proč (i do my/profile.md, Co tomu odporuje):“
- section, result: „Výsledek“
- verdict: „Prokázáno / skoro (co chybí a jaký důkaz rozhodne):“
- case: „Případ v portfoliu: my/portfolio/<krátký-název>.md“
