# SidneyBissoli/medical-terminologies-mcp

ICD-11, ICF, LOINC, RxNorm, MeSH, ATC and CID-10 behind one server.

- Code: https://github.com/SidneyBissoli/medical-terminologies-mcp
- Licence: MIT
- Main language: TypeScript
- **Analysed version: v5.2.2, commit `025d578` of 2026-12-30**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 19 stars, last change 2026-12-30, latest release v5.2.2

## What a person can do

- Find a code, map ICD-10 to ICD-11, compare versions

## Limits

- Each terminology keeps its own licence

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | · | stores or serves lab results |
| Labs from PDF or photo | · | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | ● | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | · | weight, blood pressure and similar |
| Wearables | · | data of phones and devices |
| Workouts | · | training sessions |
| Genome | · | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | · | tells which checks are due |
| Trends | · | changes over time, computed by the software |
| Reference data | ● | terms, literature, food or medicine databases |
| Write through MCP | · | the assistant can add or change data |
| Review step | · | data sent by the assistant waits for a yes |
| Correct or undo | · | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | · | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | · | instructions to run it on your own server |
| Export | · | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

37 tools.

Names found in the code, list not complete:
`atc_classify` `atc_lookup` `atc_members` `compose_functioning` `find_equivalent` `harmonize_terms` `icf_lookup` `icf_search` `loinc_answers` `loinc_details` `loinc_panels` `loinc_search` `map_icd10_to_icd11` `match_value_set` `mesh_descriptor` `mesh_qualifiers` `mesh_search` `mesh_tree` `rxnorm_classes` `rxnorm_concept` `rxnorm_ingredients` `rxnorm_ndc` `rxnorm_search` `terminology_diff` `terminology_versions` `validate_codes`
