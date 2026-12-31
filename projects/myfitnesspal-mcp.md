# Mason-Levyy/myfitnesspal-mcp

Unofficial bridge to a MyFitnessPal diary.

- Code: https://github.com/Mason-Levyy/myfitnesspal-mcp
- Licence: MIT
- Main language: Python
- **Analysed version: v0.7.0, commit `e93a34a` of 2026-12-24**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 53 stars, last change 2026-12-25, latest release v0.7.0

## What a person can do

- Search a food and log it
- Change or delete diary entries
- Export the history

## Limits

- MyFitnessPal has no public interface: it can break
- Needs the browser session of the person

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | · | stores or serves lab results |
| Labs from PDF or photo | · | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | · | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | ● | food and nutrients |
| Body measures | ● | weight, blood pressure and similar |
| Wearables | · | data of phones and devices |
| Workouts | ● | training sessions |
| Genome | · | genetic findings |
| Symptoms | ◐ | symptoms or how the person feels |
| What is due | · | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ◐ | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | · | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | · | instructions to run it on your own server |
| Export | ● | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

26 tools.


`fitness_bulk_export` `fitness_clear_food_pin` `fitness_complete_day` `fitness_create_custom_food` `fitness_create_recipe` `fitness_create_saved_meal` `fitness_delete_custom` `fitness_delete_exercise` `fitness_delete_food` `fitness_draft_food` `fitness_get_day` `fitness_get_exercise` `fitness_get_exercise_entries` `fitness_get_note` `fitness_get_trends` `fitness_list_custom` `fitness_list_food_pins` `fitness_log_custom` `fitness_log_feel` `fitness_log_food` `fitness_log_note` `fitness_log_water` `fitness_log_weight` `fitness_modify_food` `fitness_quick_add` `fitness_search_food`
