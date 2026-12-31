# akutishevsky/nutrition-mcp

Food, water, weight and sleep log used by talking to the assistant.

- Code: https://github.com/akutishevsky/nutrition-mcp
- Licence: MIT
- Main language: TypeScript
- **Analysed version: v1.38.0, commit `c1185d5` of 2026-12-28**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 134 stars, last change 2026-12-28, latest release v1.38.0

## What a person can do

- Log a meal from text or photo
- See cards with what is left today
- Look up foods in USDA FoodData Central and Open Food Facts
- Export everything or delete the account from the chat

## Limits

- The assistant estimates what is not in a database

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
| Wearables | ◐ | data of phones and devices |
| Workouts | · | training sessions |
| Genome | · | genetic findings |
| Symptoms | · | symptoms or how the person feels |
| What is due | · | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | ● | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ◐ | data sent by the assistant waits for a yes |
| Correct or undo | ● | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | ● | MCP Apps interface |
| Skill files | · | ships SKILL.md files for assistants |
| Local connection (stdio) | · | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | ● | the MCP connection uses OAuth |
| Hosted by the author | ● | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | ● | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

61 tools.


`bulk_import_meals` `confirm_planned_meal` `delete_account` `delete_active_calories` `delete_body_measurement` `delete_meal` `delete_planned_meal` `delete_saved_meal` `delete_sleep` `delete_water` `delete_weight` `export_all_data` `get_active_calories` `get_body_measurements` `get_current_time` `get_digest` `get_food_macros` `get_goal_progress` `get_meal_patterns` `get_meal_plan` `get_meals_by_date` `get_meals_by_date_range` `get_meals_today` `get_nutrition_goals` `get_nutrition_summary` `get_profile` `get_saved_meals` `get_sleep` `get_trends` `get_water_by_date` `get_water_today` `get_weight_by_date` `get_weight_by_date_range` `get_weight_today` `get_weight_trends` `log_active_calories` `log_body_measurement` `log_meal` `log_saved_meal` `log_sleep` `log_water` `log_weight` `lookup_barcode` `plan_meal` `save_meal` `search_foods` `search_meals` `set_activity_credit` `set_alcohol_tracking` `set_language` `set_length_unit` `set_nutrition_goals` `set_timezone` `set_weight_unit` `set_widget_display` `start_meal_import` `update_body_measurement` `update_meal` `update_planned_meal` `update_saved_meal` `update_weight`
