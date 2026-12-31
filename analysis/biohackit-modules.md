# The list against the modules of biohack.it

[biohack.it](https://github.com/hackingbiology/biohackit) describes itself in 26 modules (`openspec/specs/`, read at commit `f307712` of 2026-12-31). This page asks, for each module: which projects of this list do the same thing, and what is worth reusing or copying.

Method: the specs read against the project pages of this list and against the code of the versions named there. For OwnHealth, health-os, roadmap, mirobody and cairn the code was read in more depth ([Personal records in depth](personal-records.md)). **Nothing was installed or run.** A match means the same idea is present, not that the code fits as it is.

**Licences.** biohack.it is AGPL-3.0-or-later. Code under MIT, Apache-2.0 or AGPL-3.0, the three licences found in this list, can be reused in it, keeping the notices. Data files can have other terms: OwnHealth keeps a table of them (`docs/guidelines.md`), and terminologies such as LOINC have their own.

## Summary

| biohack.it module | Closest projects | What to take |
|---|---|---|
| Biomarkers and labs | OwnHealth, health-os, mirobody, cairn | Import with checks and review, LOINC and UCUM, PhenoAge |
| Measurement planning | OwnHealth | The next-draw planner |
| Safety guardrails | health-os, OwnHealth | Critical values in code, deterministic checks |
| Statistical methodology | health-os, OwnHealth, quantified-self-mcp | Reference change value, strength labels |
| Genomics | OwnHealth, mirobody | CPIC gene and drug rules |
| Interventions and catalog | open-drug-data-mcp, medical-terminologies-mcp | Codes for substances and medicines |
| Evidence layer | pubcrawl, roadmap | Literature with identifiers; cards with a source |
| Pills management | peakfade, health-os | Dose log; supplement as a product type |
| Agent access | OwnHealth, roadmap, healthclawguardrails | Scoped tokens, OAuth, propose then confirm |
| Dashboards and doctor view | OwnHealth, health-os, cairn, botkin | Doctor summary with sources |
| Management and delegation | OwnHealth | Roles of guardian, caregiver, viewer |
| Nutrition management | mcp-opennutrition, health-os, cairn | Food data; nutrient profile |
| Exercise reporting | hevy-mcp, openGym, cairn, wearables | Workout and VO2max data |
| Daily log and adherence | nutrition-mcp, peakfade | Log from the chat, with a card to confirm |
| Data standards and typing | mirobody, OwnHealth, FHIR servers | LOINC, UCUM, ICPC-3, FHIR, IPS |
| Therapeutics management | none found | |
| Studies N-of-1 | none found | |
| Protocols | none found | |
| Community and social | none found | |
| Analytics and open data | Health-Agent-Environment, in part | Synthetic patients for tests |
| Procurement and inventory | none found | |
| Related initiatives | this list | The list itself |

Not compared: accounts and profiles, AI uses and attribution, domain model, scientific method and evidence. They are about the platform's own rules more than about functions found elsewhere.

## Module by module

### Biomarkers and labs

biohack.it asks for a coded analyte registry, three ranges per analyte, a deterministic import from PDF, photo and CSV, manual entry of equal standing, human review before saving, freshness, biological clocks with PhenoAge, and the original file kept.

- **OwnHealth** (v1.0.6) is the nearest: a PDF is read by table rules without a model, every row is checked (LOINC, unit dimension, plausibility, value found on the page) and waits for review unless every check passes. The source file and the position of each value are kept. Value too old and never measured are rules. Limits: 209 LOINC codes, one lab template.
- **health-os** (v0.6.0): values wait as pending until approved; names and units are normalised with synonyms in several languages.
- **mirobody** (1.6.7): LOINC, UCUM and ICPC-3 by offline rules; aliases for Chinese labs are in `mirobody/res/loinc/aliases_src/`. The same could be done for Italian lab names.
- **cairn** (v2.10.0): computes the Levine PhenoAge from the panel in code (`src/repo/standing.ts`), and keeps the lab's own flag apart from an "optimal" band, close to the three ranges of biohack.it.
- No project found has Italian lab templates or Italian analyte names.

### Measurement planning

biohack.it computes the panel from the active interventions, pools analytes into one draw and treats overdue as a safety signal.

- **OwnHealth** has a next-draw planner (`server/crates/ownhealth-rules/src/next_draw.rs`): one list of analytes to ask for at the next draw, each with its LOINC code, the rule and the source behind it, grouped by preparation (fasting, morning urine, biotin pause, from `data/prevention/draw_prep.yaml`). One rule already starts from what the person takes: ferritin for a person on iron. It is the closest idea in the list; it does not start from a protocol.
- health-os and roadmap have screening calendars, but by age and sex, not by intervention.

### Safety guardrails

biohack.it asks for baseline before a protocol, inherited safety markers, dose sanity, interaction and critical-value alerts, escalation with a ready sheet.

- **health-os**: critical values checked in code when a value comes in, before review, with a unit check; deterministic checks on total daily paracetamol and biotin before a lab test; questions on interactions are sent to a doctor or pharmacist; a fixed crisis answer (`safety/critical_values.py`, README).
- **OwnHealth**: gene and drug rules from CPIC and DPWG, a drug check, and wording rules that refuse advice in templates.
- **healthclawguardrails** (v2.1.0): identifiers removed before the assistant sees data, propose then commit, audit trail.
- Dose sanity for supplements or peptides: not found.

### Statistical methodology

biohack.it asks to separate biological change from analytical noise, declare missing data and show uncertainty.

- **health-os** computes the reference change value from published within-person variation and gives no verdict for a marker without one (`analytics/rcv.py`), plus Mann-Kendall trends.
- **OwnHealth** has the same idea as a rule kind (`rcv`).
- **quantified-self-mcp** (v0.13.0) shows gaps and device changes and puts a strength label on each claim.

### Genomics

- **OwnHealth**: genome findings with CPIC and DPWG rules, gene and lab pairs (HFE with ferritin, LPA with Lp(a)), and extra consent for sensitive findings.
- **mirobody**: 23andMe, AncestryDNA, WeGene and VCF files, questions by rsID or gene, CPIC coverage.
- gVCF kept as raw and public by default: not found. Both projects treat genome data as private.

### Interventions and catalog

- **open-drug-data-mcp** (v0.1.1): open data on medicines, supplements and cosmetics, identifiers resolved across databases.
- **medical-terminologies-mcp** (v5.2.2): ATC, RxNorm, MeSH, LOINC, ICD-11.
- A catalog of substances with peptides and animal-derived doses: not found.

### Evidence layer

- **pubcrawl** (v2.11.1): PubMed, Europe PMC, labels and trials, with verifiable identifiers.
- **roadmap**: supplement cards and screening pages with sources, and a part where the author's own view is marked as not a guideline.
- Claims graded and linked to a biomarker: not found.

### Pills management

- **peakfade**: doses, side effects and an estimated level over time, with a card in the chat.
- **health-os**: one tool records medicines and supplements, with dose, times per day and route.
- Slots across the day, spacing, with or without food: not found.

### Agent access

biohack.it wants a revocable read-only token and an MCP gateway that respects visibility per item.

- **OwnHealth**: tokens with read scopes per category and a separate write scope that can only propose (`docs/design/architecture.md`), OAuth 2.1; proposals wait for review.
- **roadmap**: hosted MCP that keeps no data, and a local one over the same file.
- See also [What each AI allows](ai-clients.md) and [Being listed by Claude and ChatGPT](directories.md).

### Dashboards and doctor view

- **OwnHealth**: two-page doctor summary and International Patient Summary, every value with its source, shared by link with a PIN.
- **health-os**: doctor-visit brief and a record of what was shown to a doctor.
- **cairn** and **botkin**: doctor packet or PDF.
- Cohort comparison and literature against observed: not found.

### Management and delegation

- **OwnHealth**: roles of owner, guardian, caregiver and viewer per profile, each with its scopes (`docs/design/architecture.md`). Close to the managing user of biohack.it, for family rather than for a clinic.

### Nutrition, exercise, daily log

- Food data: **mcp-opennutrition**. Food log with nutrient profile: **health-os**, **nutrition-mcp**, **cairn**.
- Workouts: **hevy-mcp**, **openGym**, **cairn**. VO2max from devices: OwnHealth, health-os, cairn and the wearable connectors.
- Log from the chat with a card to confirm: **nutrition-mcp**, **peakfade**.
- TDEE from the weight trend: **cairn**. Eating patterns such as fasting: not checked.

### Where nothing in the list helps

Therapy sessions (sauna, cold, light, oxygen), N-of-1 studies with endpoints declared first, protocols that can be copied and versioned, community, open data across people, procurement. These are the parts that make biohack.it different.

## Short list

1. **OwnHealth**: labs, next-draw planner, rule pack, roles, agent access. The most to study.
2. **health-os**: critical values, reference change value, "not yet" in screening.
3. **mirobody**: name and unit standard, as a model for Italian lab names.
4. **cairn**: PhenoAge in code, optimal band apart from the lab range.
5. **open-drug-data-mcp** and **medical-terminologies-mcp**: codes for the substance catalog.

Not tried yet. The next step is to run the first two with a made-up patient, on a machine separate from any real data.
