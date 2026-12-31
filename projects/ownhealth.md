# GeiserX/OwnHealth

Self-hosted labs, documents, devices and genome, with a source behind every value and no AI inside.

- Code: https://github.com/GeiserX/OwnHealth
- Licence: AGPL-3.0
- Main language: Rust
- **Analysed version: v1.0.6, commit `183f48f` of 2026-12-31**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 14 stars, last change 2026-12-31, latest release v1.0.6

## What a person can do

- Follow lab results from PDF, each linked to page and position
- Review uncertain results before they count
- See which screenings and vaccines are due, for Spain and the US
- Let the assistant propose a change

## Limits

- The person runs the server
- No hosted version found

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | ● | stores or serves lab results |
| Labs from PDF or photo | ● | lab results taken from a document |
| Clinical records | ● | FHIR, patient portals or medical documents |
| Medicines | ● | medicines a person takes, or data on medicines |
| Supplements | ● | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | ◐ | weight, blood pressure and similar |
| Wearables | ● | data of phones and devices |
| Workouts | · | training sessions |
| Genome | ● | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | ● | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ● | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | · | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | ● | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | ● | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

22 tools.


`check_drug` `get_cycle_history` `get_document_page` `get_family_history` `get_genome_findings` `get_health_status` `get_note` `get_source` `get_timeline` `get_trend` `get_wearables` `list_care_directives` `list_cycle_entries` `list_documents` `list_genome_comparisons` `list_notes` `list_pending_documents` `list_profiles` `list_records` `lookup_variant` `propose_change` `search_observations`
