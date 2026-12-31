# aks129/HealthClawGuardrails

Reference implementation of privacy and safety checks between an assistant and a FHIR server.

- Code: https://github.com/aks129/HealthClawGuardrails
- Licence: MIT
- Main language: Python
- **Analysed version: v2.1.0, commit `f537b08` of 2026-12-27**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 37 stars, last change 2026-12-30, latest release v2.1.0

## What a person can do

- Remove personal identifiers before the assistant sees data
- Propose a change first, commit it after
- Keep an audit trail

## Limits

- The authors state that no clinician has signed off yet

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | ● | stores or serves lab results |
| Labs from PDF or photo | · | lab results taken from a document |
| Clinical records | ● | FHIR, patient portals or medical documents |
| Medicines | · | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | · | weight, blood pressure and similar |
| Wearables | · | data of phones and devices |
| Workouts | · | training sessions |
| Genome | · | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | ● | tells which checks are due |
| Trends | · | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ● | data sent by the assistant waits for a yes |
| Correct or undo | · | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | ● | MCP Apps interface |
| Skill files | ● | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | ● | the MCP connection uses OAuth |
| Hosted by the author | ◐ | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | · | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

29 tools.

Names found in the code, list not complete:
`action_commit` `action_propose` `action_status` `care_gaps` `context_get` `curatr_apply_fix` `curatr_evaluate` `fhir_commit_write` `fhir_compiled_truth` `fhir_get_token` `fhir_interpret_labs` `fhir_lastn` `fhir_permission_evaluate` `fhir_propose_write` `fhir_read` `fhir_search` `fhir_seed` `fhir_stats` `fhir_subscription_topics` `fhir_validate` `guardrail_conformance` `propose_action` `questionnaire_extract` `questionnaire_populate` `rx_transfer_request` `shl_generate` `sources_check` `wearables_sync_status`
