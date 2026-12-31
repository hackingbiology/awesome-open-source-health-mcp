# DrBradStanfield/roadmap

Personal record in one JSON file kept in the person's own cloud, with a preventive plan that cites its sources.

- Code: https://github.com/DrBradStanfield/roadmap
- Licence: MIT
- Main language: TypeScript
- **Analysed version: v1.0.2, commit `43a7aac` of 2026-12-31**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 13 stars, last change 2026-12-31, latest release v1.0.2

## What a person can do

- Read the record and the plan from Claude or ChatGPT
- Drop a lab file in the chat: the assistant reads it, the server checks names and units, the person confirms
- Correct a value: the old one stays, marked as an error
- Report a missing function from the chat

## Limits

- Hosted connection only with Dropbox or Google Drive
- Not listed in the ChatGPT directory: declined as a health app on 2026-10-29, by the author's own account

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | ● | stores or serves lab results |
| Labs from PDF or photo | ● | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | ● | medicines a person takes, or data on medicines |
| Supplements | ● | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | ● | weight, blood pressure and similar |
| Wearables | · | data of phones and devices |
| Workouts | · | training sessions |
| Genome | · | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | ● | tells which checks are due |
| Trends | ◐ | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ● | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | ● | the MCP connection uses OAuth |
| Hosted by the author | ● | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | ● | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

9 tools.


`read_record` `get_plan` `add_measurement` `add_lab_values` `correct_value` `update_profile` `import_documents` `file_results` `report_feedback`
