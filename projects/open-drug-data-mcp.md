# knorby/open-drug-data-mcp

Open data on medicines, supplements and cosmetics, with citations.

- Code: https://github.com/knorby/open-drug-data-mcp
- Licence: Apache-2.0
- Main language: TypeScript
- **Analysed version: v0.1.1, commit `8ab4652` of 2026-12-28**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 1 stars, last change 2026-12-29, latest release v0.1.1

## What a person can do

- Search a product or an ingredient
- Resolve identifiers across databases

## Limits

- Local use, read only

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | · | stores or serves lab results |
| Labs from PDF or photo | · | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | ● | medicines a person takes, or data on medicines |
| Supplements | ● | supplements a person takes, or data on supplements |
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
| Skill files | ● | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | · | can be reached at an address |
| Sign-in for MCP (OAuth) | · | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | · | instructions to run it on your own server |
| Export | · | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

6 tools.


`drugdata_get_ingredient` `drugdata_get_product` `drugdata_ping` `drugdata_search_ingredients` `drugdata_search_products` `drugdata_search_references`
