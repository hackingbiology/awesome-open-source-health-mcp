# Personal records in depth

A closer look at the five personal health records in this list that keep lab results, medicines or supplements, and a list of what is due. Same versions as their pages. Method: README, documents and source code read on 2026-12-31. **None was installed and no code was run.** File paths point to the version read.

| Project | Version read | Labs come in | Checks on a lab value | What is due | Medicines and supplements |
|---|---|---|---|---|---|
| [OwnHealth](../projects/ownhealth.md) | v1.0.6, `183f48f` | PDF read by table rules, no model; OCR rows wait | LOINC code, unit dimension, plausibility, value found on the page, identity, dates | Country files with a source per row: Spain 10 rows, US 9 rows | Kept apart, same table |
| [health-os](../projects/health-os.md) | v0.6.0, `b875752` | The assistant reads the file and sends rows; they wait as pending | Names and units normalised; critical values in code, before review | 15 rules in code, with "not yet" | One tool, a product type for supplements |
| [roadmap](../projects/roadmap.md) | v1.0.2, `43a7aac` | The assistant reads the file; the server checks names and units; the person confirms | Names and units | Screening pages with US sources, plus the author's own differences | Supplement cards with references |
| [mirobody](../projects/mirobody.md) | 1.6.7, `ccd3f0c` | Table rules first, a model only for what they leave | LOINC, ICPC-3 and UCUM by offline rules | Not found | Not found |
| [cairn](../projects/cairn.md) | v2.10.0, `d71da3b` | Not read in depth | The lab's own flag kept apart from an "optimal" band | In part | Supplements kept; not read in depth |

## OwnHealth

The most complete of the five for labs and what is due.

- **No model reads the documents.** A PDF is read with words and positions per page, then vendor rules or generic table rules. A row is accepted alone only when every check passes and its confidence is at least 0.95; anything else waits for the person. Rows proposed by an assistant never count alone (`docs/design/architecture.md`, "PDF import path").
- **A deterministic rule pack.** The same inputs give the same output, with a hash. Kinds of rule: value too old, never measured, outside the lab's own range, change larger than the reference change value, trend, gene with drug, gene with lab, follow-up passed (`docs/design/architecture.md`, section 11). Rule files are in `data/rules/pack/`.
- **What is due, one file per country.** `data/prevention/es.yaml` (10 rows: cancer screenings and vaccines) and `data/prevention/us.yaml` (9 rows). Each row has ages, sex, interval, what counts as done, and a link to its source. `docs/guidelines.md` explains how to add a country without writing Rust, and keeps a table with the licence of each source. The wording check refuses advice such as "you should" or "take".
- **Supplements** are a separate kind beside medicines. One rule uses them: ferritin never measured for a person on iron (`data/rules/pack/screening.yaml`).
- **Export.** The README lists a full export and FHIR and IPS bundles. This page changes its value from "in part" to "yes".
- **Limits stated by the README:** one lab template, for a made-up lab; a LOINC subset of 209 codes, and results outside it wait in review; OCR rows wait in review. Italian is a beta interface language, but there is no Italian list of what is due.

## health-os

A small Python server where the safety parts are plain code.

- **What is due:** `analytics/screening.py` has 15 rules (blood pressure, lipids, glucose, HIV, hepatitis B and C, tetanus, dental, check-up, self-exams, mood, hearing, colonoscopy, PSA). Each has a reason, but no link to a guideline. Some reasons are written for one country. It can say "not yet", to avoid tests that are not needed.
- **Critical values** are checked when a value comes in, before review, and shown even while it waits. A limit applies only when the unit matches, so mg/dL is never compared with mmol/L (`safety/critical_values.py`). Messages in English, Ukrainian and Spanish.
- **Supplements.** `record_medication` takes a product type: prescription, over the counter, supplement or herbal (`mcp_server/write_tools.py`). This page changes its value from "not found" to "yes".
- **Limits stated by the README:** local connection only; SCORE2, ASCVD and FRAX check only the age range, the formulas are not written yet; not yet tried end to end with a local model.

## roadmap

A record in one JSON file in the person's own cloud, with a preventive plan that cites its sources.

- **What is due:** screening pages in `packages/health-core/src/library/` (bowel, breast, cervix, lung, prostate, bone density, endometrium). They cite US sources, mostly the American Cancer Society and the USPSTF. Each page has a part "where the plan differs", where the author's own choice is marked as not a guideline figure.
- **Supplements:** 13 cards (creatine, omega-3, magnesium, vitamin D3 and K2, glycine, taurine and others); references for the cards are in `evidence-general.ts`, and we did not check that every card has one. This is the closest to what biohack.it wants, and also the most opinionated part.
- **Corrections append:** the old row stays, marked as entered in error.
- **To know:** the same code is also built as an extension of the author's web shop. The hosted connector holds the record in memory only for one request; email reminders are the one place where screening names and dates reach the author's server (README).

## mirobody

Strong on putting names and units into one standard; not a list of what is due.

- **Standard:** the open source edition codes tests with LOINC, symptoms with ICPC-3 and units with UCUM, by offline rules that give the same answer every time (`docs/standardization.md`).
- **Two editions:** the README says that the company's larger list of indicators, with reference ranges and conversions, and indicators such as body age, are closed and **not in this edition**.
- Medicines, supplements and a list of what is due: not found.

## cairn

A coach over training, food, sleep and labs. A flagged lab changes food and training advice, each with a reason and a citation, and a doctor packet groups the results. Not read in depth: the code has lab and supplement modules (`src/repo/lab-range.ts`, `src/repo/supplements.ts`) that we did not check line by line.

## What this means for a project like biohack.it

- To copy: OwnHealth's country files and its licence table, health-os's "not yet" and its unit check on critical values, roadmap's cards with a reason and a source for each supplement.
- Nobody has a list of what is due for Italy. In OwnHealth it would be one YAML file, from a source whose licence allows it.
- Worth trying first: OwnHealth and health-os, both with a made-up patient. Not tried yet.
