# andronaft/health-os

Local health record whose safety checks are plain code: critical values, screening calendar, weekly report.

- Code: https://github.com/andronaft/health-os
- Licence: AGPL-3.0
- Main language: Python
- **Analysed version: v0.6.0, commit `b875752` of 2026-12-27**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 3 stars, last change 2026-12-29, latest release v0.6.0

## What a person can do

- Give a lab PDF to the assistant: values wait as pending until approved
- See trends and unusual values against the own baseline
- Prepare a doctor visit

## Limits

- Connection only on the same computer
- Risk calculators check the age range only: the formulas are not there yet

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | ● | stores or serves lab results |
| Labs from PDF or photo | ● | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | ● | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | ● | food and nutrients |
| Body measures | ● | weight, blood pressure and similar |
| Wearables | ● | data of phones and devices |
| Workouts | · | training sessions |
| Genome | · | genetic findings |
| Symptoms | ◐ | symptoms or how the person feels |
| What is due | ● | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ● | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | · | can be reached at an address |
| Sign-in for MCP (OAuth) | · | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | · | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

44 tools.

Names found in the code, list not complete:
`approve_staged_source` `check_data_quality` `check_medication_safety` `correct_pending_observation` `crisis_resources` `delete_meal` `get_allergies` `get_anomalies` `get_diagnoses` `get_emergency_packet` `get_habits` `get_health_summary` `get_medications` `get_open_results` `get_screening_recommendations` `get_timeline` `get_trend` `get_weekly_report` `list_meal_templates` `list_pending_reviews` `log_from_template` `log_meal` `map_pending_observation` `mark_shown_to_doctor` `nutrition_report` `prepare_doctor_visit` `query_food` `query_nutrition` `query_observations` `record_allergy` `record_diagnosis` `record_habit` `record_medication` `reject_pending_observation` `salt_and_blood_pressure` `save_meal_template` `set_profile` `sql_query` `stage_lab_panel` `stop_medication` `update_habit` `update_meal` `update_medication`
