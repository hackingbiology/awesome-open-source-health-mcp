# thetahealth/mirobody

Self-hosted health record that puts lab reports, devices, photos and genetic files into one standard of names and units.

- Code: https://github.com/thetahealth/mirobody
- Licence: Apache-2.0
- Main language: Python
- **Analysed version: 1.6.7, commit `ccd3f0c` of 2026-12-30**, read on 2026-12-31
- Method: README and source code read; not installed
- On 2026-12-31: 2032 stars, last change 2026-12-30, latest release 1.6.7

## What a person can do

- Upload a report and see the result join the trend of the same test, also when laboratories name it differently
- Ask questions with the file behind every number
- Use the terminology engine alone, offline, as MCP tools
- Run everything on one machine with local models

## Limits

- Reading documents needs a model API key, or local models with 16 GB of memory
- The MCP link from the app expires, 10 days by default

## Functions

| Function | Found | Meaning |
|---|:-:|---|
| Lab results | ● | stores or serves lab results |
| Labs from PDF or photo | ● | lab results taken from a document |
| Clinical records | · | FHIR, patient portals or medical documents |
| Medicines | · | medicines a person takes, or data on medicines |
| Supplements | · | supplements a person takes, or data on supplements |
| Nutrition | · | food and nutrients |
| Body measures | · | weight, blood pressure and similar |
| Wearables | ● | data of phones and devices |
| Workouts | · | training sessions |
| Genome | ● | genetic findings |
| Symptoms | ● | symptoms or how the person feels |
| What is due | · | tells which checks are due |
| Trends | ● | changes over time, computed by the software |
| Reference data | · | terms, literature, food or medicine databases |
| Write through MCP | ● | the assistant can add or change data |
| Review step | ◐ | data sent by the assistant waits for a yes |
| Correct or undo | · | a recorded item can be corrected, edited or undone through MCP |
| Cards in the chat | · | MCP Apps interface |
| Skill files | ● | ships SKILL.md files for assistants |
| Local connection (stdio) | ● | runs beside the assistant on the computer |
| Remote connection (HTTP) | ● | can be reached at an address |
| Sign-in for MCP (OAuth) | · | the MCP connection uses OAuth |
| Hosted by the author | · | the author runs a public address |
| Own server | ● | instructions to run it on your own server |
| Export | · | the person can take the data out |

● yes · ◐ in part or not clear · `·` not found, which does not mean missing

## MCP tools

Number not determined.
