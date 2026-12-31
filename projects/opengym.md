# DuarteSantos8/openGym

Self-hosted workout tracker with an optional MCP server.

- Code: https://github.com/DuarteSantos8/openGym
- Licence: AGPL-3.0
- Main language: JavaScript
- **Analysed version: v1.4.7, commit `1160bc00` of 2026-12-13**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 28275 stars, last change 2026-12-30, latest release v1.4.7

## What a person can do

- Ask about routines, progress and muscle balance
- Create a routine or log a workout

## Limits

- MCP server is optional and separate from the app

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | · | stores or serves lab results |
| Labs from PDF or photo | · | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | · | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | ● | weight, blood pressure and similar |
| Wearables | · | data of phones and devices |
| Workouts | ● | training sessions |
| Genome | · | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | · | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | · | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | ● | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | ◐ | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

19 tools.


`create_exercise` `create_routine` `delete_routine` `estimate_1rm` `get_bodyweight` `get_measurements` `get_programme` `get_routine` `get_week_plan` `get_workout` `list_favourites` `list_routines` `list_workouts` `log_bodyweight` `log_workout` `muscle_balance` `preview_session` `search_exercises` `update_routine`
