# Awesome Open Source Health MCP

> Open source health software that an AI assistant can use through the Model Context Protocol (MCP), compared function by function.

31 projects: personal records, food, training, devices, reference data. For each one: what a person can do, its limits, its functions, and **the exact version that was read**.

**Please read first.** The projects were analysed from their README and their code, with the help of an AI. None was installed, and no doctor reviewed this list. A project in the list is not a recommendation, and none of this is medical advice. Health data that you show to an assistant go to the company that runs it.

**Useful pages:** [What each AI allows](analysis/ai-clients.md) · [Being listed by Claude and ChatGPT](analysis/directories.md) · [Patterns worth copying](analysis/patterns.md) · [Personal records in depth](analysis/personal-records.md) · [Against the modules of biohack.it](analysis/biohackit-modules.md) · [Data for machines](data/projects.json)

<!-- This file is written by scripts/render.py. Change data/projects.json or scripts/intro.md. -->

## Personal health records

Labs, medicines, supplements, documents in one place.

- [thetahealth/mirobody](https://github.com/thetahealth/mirobody) - Self-hosted health record that puts lab reports, devices, photos and genetic files into one standard of names and units. `Apache-2.0` · 2032 stars · [analysis](projects/mirobody.md).
- [EnriqueNeyra/syntropy-health](https://github.com/EnriqueNeyra/syntropy-health) - Self-hosted record from US patient portals, Apple Health, Oura, WHOOP and Garmin. `AGPL-3.0` · 22 stars · [analysis](projects/syntropy-health.md).
- [GeiserX/OwnHealth](https://github.com/GeiserX/OwnHealth) - Self-hosted labs, documents, devices and genome, with a source behind every value and no AI inside. `AGPL-3.0` · 14 stars · [analysis](projects/ownhealth.md).
- [DrBradStanfield/roadmap](https://github.com/DrBradStanfield/roadmap) - Personal record in one JSON file kept in the person's own cloud, with a preventive plan that cites its sources. `MIT` · 13 stars · [analysis](projects/roadmap.md).
- [zilet/cairn](https://github.com/zilet/cairn) - Self-hosted wellness coach over training, food, sleep and labs; states more than 300 MCP tools. `MIT` · 13 stars · [analysis](projects/cairn.md).
- [andronaft/health-os](https://github.com/andronaft/health-os) - Local health record whose safety checks are plain code: critical values, screening calendar, weekly report. `AGPL-3.0` · 3 stars · [analysis](projects/health-os.md).
- [CrankAddict/peakfade](https://github.com/CrankAddict/peakfade) - Log for GLP-1 and any other medicine or supplement, with an estimated level over time. `AGPL-3.0` · 3 stars · [analysis](projects/peakfade.md).
- [botkin-health/Botkin](https://github.com/botkin-health/Botkin) - Health companion in Telegram: food by photo, voice or text, labs, supplements and devices. `AGPL-3.0` · 2 stars · [analysis](projects/botkin.md).

## Nutrition

Food logs and food data.

- [deadletterq/mcp-opennutrition](https://github.com/deadletterq/mcp-opennutrition) - Food composition database with more than 300,000 items and barcode search. `MIT` · 218 stars · [analysis](projects/mcp-opennutrition.md).
- [akutishevsky/nutrition-mcp](https://github.com/akutishevsky/nutrition-mcp) - Food, water, weight and sleep log used by talking to the assistant. `MIT` · 134 stars · [analysis](projects/nutrition-mcp.md).
- [Mason-Levyy/myfitnesspal-mcp](https://github.com/Mason-Levyy/myfitnesspal-mcp) - Unofficial bridge to a MyFitnessPal diary. `MIT` · 53 stars · [analysis](projects/myfitnesspal-mcp.md).

## Training

Workouts and routines.

- [DuarteSantos8/openGym](https://github.com/DuarteSantos8/openGym) - Self-hosted workout tracker with an optional MCP server. `AGPL-3.0` · 28275 stars · [analysis](projects/opengym.md).
- [chrisdoc/hevy-mcp](https://github.com/chrisdoc/hevy-mcp) - Workouts, routines and body measures of the Hevy app. `MIT` · 570 stars · [analysis](projects/hevy-mcp.md).

## Phones and wearables

Data that devices collect.

- [neiltron/apple-health-mcp](https://github.com/neiltron/apple-health-mcp) - Queries on an Apple Health export, on the own computer. `MIT` · 584 stars · [analysis](projects/apple-health-mcp.md).
- [the-momentum/apple-health-mcp-server](https://github.com/the-momentum/apple-health-mcp-server) - Explores an Apple Health export with different databases. `MIT` · 297 stars · [analysis](projects/apple-health-mcp-server.md).
- [shashankswe2020-ux/whoop-mcp](https://github.com/shashankswe2020-ux/whoop-mcp) - WHOOP recovery, sleep, strain and workouts. `MIT` · 192 stars · [analysis](projects/whoop-mcp.md).
- [Mason-Levyy/garmin-personal-mcp](https://github.com/Mason-Levyy/garmin-personal-mcp) - Garmin data through the official Personal API, read only. `MIT` · 114 stars · [analysis](projects/garmin-personal-mcp.md).
- [soma-intelligence/open-health-sync](https://github.com/soma-intelligence/open-health-sync) - One interface over many devices and services, self-hosted. `AGPL-3.0` · 104 stars · [analysis](projects/open-health-sync.md).
- [davidmosiah/google-health-mcp](https://github.com/davidmosiah/google-health-mcp) - Google Health API: Fitbit, Pixel Watch and partners, run locally. `MIT` · 97 stars · [analysis](projects/google-health-mcp.md).
- [roian6/apple-health-ai-bridge](https://github.com/roian6/apple-health-ai-bridge) - iPhone app that syncs Apple Health to a local database served over MCP. `Apache-2.0` · 57 stars · [analysis](projects/apple-health-ai-bridge.md).
- [akutishevsky/withings-mcp](https://github.com/akutishevsky/withings-mcp) - Withings scales, sleep, heart and activity. `MIT` · 51 stars · [analysis](projects/withings-mcp.md).
- [Thecimal/quantified-self-mcp](https://github.com/Thecimal/quantified-self-mcp) - Personal exports with quality checks and a label on how strong each claim is. `MIT` · 45 stars · [analysis](projects/quantified-self-mcp.md).
- [meltforce/FreeReps](https://github.com/meltforce/FreeReps) - Self-hosted server and dashboard for Apple Health and strength training. `MIT` · 42 stars · [analysis](projects/freereps.md).
- [PulsHealth/pulshealth](https://github.com/PulsHealth/pulshealth) - Apple Health to files or to an own database, with dashboard and read-only MCP. `Apache-2.0` · 36 stars · [analysis](projects/pulshealth.md).

## Reference data and evidence

Terms, literature, labels.

- [SidneyBissoli/medical-terminologies-mcp](https://github.com/SidneyBissoli/medical-terminologies-mcp) - ICD-11, ICF, LOINC, RxNorm, MeSH, ATC and CID-10 behind one server. `MIT` · 19 stars · [analysis](projects/medical-terminologies-mcp.md).
- [nickjlamb/pubcrawl](https://github.com/nickjlamb/pubcrawl) - PubMed, Europe PMC, US and UK medicine labels and clinical trials. `MIT` · 17 stars · [analysis](projects/pubcrawl.md).
- [knorby/open-drug-data-mcp](https://github.com/knorby/open-drug-data-mcp) - Open data on medicines, supplements and cosmetics, with citations. `Apache-2.0` · 1 stars · [analysis](projects/open-drug-data-mcp.md).

## Health data standards

FHIR and safety layers.

- [wso2/fhir-mcp-server](https://github.com/wso2/fhir-mcp-server) - Connects an assistant to any FHIR server. `Apache-2.0` · 145 stars · [analysis](projects/wso2-fhir-mcp-server.md).
- [the-momentum/fhir-mcp-server](https://github.com/the-momentum/fhir-mcp-server) - FHIR resources plus search in documents and LOINC lookup. `MIT` · 102 stars · [analysis](projects/the-momentum-fhir-mcp-server.md).
- [aks129/HealthClawGuardrails](https://github.com/aks129/HealthClawGuardrails) - Reference implementation of privacy and safety checks between an assistant and a FHIR server. `MIT` · 37 stars · [analysis](projects/healthclawguardrails.md).

## Testing health assistants

Made-up patients and questions.

- [thetahealth/Health-Agent-Environment](https://github.com/thetahealth/Health-Agent-Environment) - Synthetic patients with a known truth and questions, to test health assistants. `MIT` · 343 stars · [analysis](projects/health-agent-environment.md).

## Who has what

● yes · ◐ in part or not clear · `·` not found, which does not mean missing. The same data are in [projects.json](data/projects.json) and [comparison.csv](data/comparison.csv).

### What it covers

| Project | Lab results | Labs from PDF or photo | Clinical records | Medicines | Supplements | Nutrition | Body measures | Wearables | Workouts | Genome | Symptoms | What is due | Trends | Reference data |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| [mirobody](projects/mirobody.md) | ● | ● | · | · | · | · | · | ● | · | ● | ● | · | ● | · |
| [roadmap](projects/roadmap.md) | ● | ● | · | ● | ● | · | ● | · | · | · | · | ● | ◐ | · |
| [syntropy-health](projects/syntropy-health.md) | ● | · | ● | ◐ | · | · | ◐ | ● | ● | · | · | · | ● | · |
| [ownhealth](projects/ownhealth.md) | ● | ● | ● | ● | ● | · | ◐ | ● | · | ● | · | ● | ● | · |
| [cairn](projects/cairn.md) | ● | ◐ | · | ◐ | ● | ● | ● | ● | ● | · | · | ◐ | ● | · |
| [health-os](projects/health-os.md) | ● | ● | · | ● | ● | ● | ● | ● | · | · | ◐ | ● | ● | · |
| [peakfade](projects/peakfade.md) | · | · | · | ● | ● | ◐ | ● | ● | · | · | ● | · | ● | · |
| [botkin](projects/botkin.md) | ● | ● | · | ◐ | ● | ● | ● | ● | ● | · | ● | · | ● | · |
| [nutrition-mcp](projects/nutrition-mcp.md) | · | · | · | · | · | ● | ● | ◐ | · | · | · | · | ● | ● |
| [mcp-opennutrition](projects/mcp-opennutrition.md) | · | · | · | · | · | ● | · | · | · | · | · | · | · | ● |
| [myfitnesspal-mcp](projects/myfitnesspal-mcp.md) | · | · | · | · | · | ● | ● | · | ● | · | ◐ | · | ● | · |
| [opengym](projects/opengym.md) | · | · | · | · | · | · | ● | · | ● | · | · | · | ● | · |
| [hevy-mcp](projects/hevy-mcp.md) | · | · | · | · | · | · | ● | · | ● | · | · | · | ● | · |
| [apple-health-mcp](projects/apple-health-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · | · | ● | · |
| [apple-health-mcp-server](projects/apple-health-mcp-server.md) | · | · | · | · | · | · | · | ● | · | · | · | · | ● | · |
| [apple-health-ai-bridge](projects/apple-health-ai-bridge.md) | · | · | · | · | · | ● | ● | ● | ● | · | · | · | ● | · |
| [pulshealth](projects/pulshealth.md) | · | · | · | · | · | · | ◐ | ● | ● | · | · | · | ● | · |
| [open-health-sync](projects/open-health-sync.md) | ● | · | · | · | · | ● | ◐ | ● | ● | · | · | · | ● | · |
| [freereps](projects/freereps.md) | · | · | · | ● | · | ● | ● | ● | ● | · | ● | · | ● | · |
| [quantified-self-mcp](projects/quantified-self-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · | · | ● | · |
| [whoop-mcp](projects/whoop-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · | · | ● | · |
| [garmin-personal-mcp](projects/garmin-personal-mcp.md) | · | · | · | · | · | ● | ● | ● | ● | · | · | · | ◐ | · |
| [google-health-mcp](projects/google-health-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · | · | ● | · |
| [withings-mcp](projects/withings-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · | · | ● | · |
| [medical-terminologies-mcp](projects/medical-terminologies-mcp.md) | · | · | · | ● | · | · | · | · | · | · | · | · | · | ● |
| [pubcrawl](projects/pubcrawl.md) | · | · | · | ● | · | · | · | · | · | · | · | · | · | ● |
| [open-drug-data-mcp](projects/open-drug-data-mcp.md) | · | · | · | ● | ● | · | · | · | · | · | · | · | · | ● |
| [wso2-fhir-mcp-server](projects/wso2-fhir-mcp-server.md) | · | · | ● | · | · | · | · | · | · | · | · | · | · | · |
| [the-momentum-fhir-mcp-server](projects/the-momentum-fhir-mcp-server.md) | · | · | ● | · | · | · | · | · | · | · | · | · | · | ● |
| [healthclawguardrails](projects/healthclawguardrails.md) | ● | · | ● | · | · | · | · | · | · | · | · | ● | · | · |
| [health-agent-environment](projects/health-agent-environment.md) | · | · | · | · | · | · | · | · | · | · | · | · | · | ● |

### How an assistant works with it

| Project | Write through MCP | Review step | Correct or undo | Cards in the chat | Skill files | Local connection (stdio) | Remote connection (HTTP) | Sign-in for MCP (OAuth) | Hosted by the author | Own server | Export |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| [mirobody](projects/mirobody.md) | ● | ◐ | · | · | ● | ● | ● | · | · | ● | · |
| [roadmap](projects/roadmap.md) | ● | ● | ● | · | · | ● | ● | ● | ● | ● | ● |
| [syntropy-health](projects/syntropy-health.md) | · | · | · | · | · | ● | ● | ◐ | · | ● | ● |
| [ownhealth](projects/ownhealth.md) | ● | ● | ● | · | · | · | ● | ● | · | ● | ● |
| [cairn](projects/cairn.md) | ● | ● | ● | · | ● | · | ● | ● | · | ● | · |
| [health-os](projects/health-os.md) | ● | ● | ● | · | · | ● | · | · | · | ● | · |
| [peakfade](projects/peakfade.md) | ● | · | ● | ● | · | · | ● | ● | ● | ● | · |
| [botkin](projects/botkin.md) | ● | ● | ● | · | · | ● | · | · | · | ● | ◐ |
| [nutrition-mcp](projects/nutrition-mcp.md) | ● | ◐ | ● | ● | · | · | ● | ● | ● | ● | ● |
| [mcp-opennutrition](projects/mcp-opennutrition.md) | · | · | · | · | · | ● | ● | · | · | ● | · |
| [myfitnesspal-mcp](projects/myfitnesspal-mcp.md) | ● | ◐ | ● | · | · | ● | ● | · | · | · | ● |
| [opengym](projects/opengym.md) | ● | · | ● | · | · | ● | ● | ● | · | ● | ◐ |
| [hevy-mcp](projects/hevy-mcp.md) | ● | · | ● | · | ● | ● | ● | ● | ● | ● | · |
| [apple-health-mcp](projects/apple-health-mcp.md) | · | · | · | · | · | ● | · | · | · | · | · |
| [apple-health-mcp-server](projects/apple-health-mcp-server.md) | · | · | · | · | · | ◐ | ◐ | · | · | ● | · |
| [apple-health-ai-bridge](projects/apple-health-ai-bridge.md) | · | · | · | · | · | ● | · | · | · | · | · |
| [pulshealth](projects/pulshealth.md) | · | · | · | · | · | ● | ● | ● | · | ● | ● |
| [open-health-sync](projects/open-health-sync.md) | · | · | · | · | ● | ● | ● | · | · | ● | · |
| [freereps](projects/freereps.md) | · | · | · | · | · | ● | ● | · | · | ● | · |
| [quantified-self-mcp](projects/quantified-self-mcp.md) | ● | · | · | · | · | ● | · | · | · | ● | ● |
| [whoop-mcp](projects/whoop-mcp.md) | ● | · | · | · | ● | ● | ● | · | · | ● | · |
| [garmin-personal-mcp](projects/garmin-personal-mcp.md) | · | · | · | · | · | ● | ● | · | · | ● | · |
| [google-health-mcp](projects/google-health-mcp.md) | ◐ | · | · | · | ● | ● | ● | · | · | · | · |
| [withings-mcp](projects/withings-mcp.md) | · | · | · | · | · | · | ● | ● | ● | · | · |
| [medical-terminologies-mcp](projects/medical-terminologies-mcp.md) | · | · | · | · | · | ● | ● | · | · | · | · |
| [pubcrawl](projects/pubcrawl.md) | · | · | · | · | ● | ● | ● | · | ◐ | ● | · |
| [open-drug-data-mcp](projects/open-drug-data-mcp.md) | · | · | · | · | ● | ● | · | · | · | · | · |
| [wso2-fhir-mcp-server](projects/wso2-fhir-mcp-server.md) | ● | · | · | · | · | ● | ● | ◐ | · | ● | · |
| [the-momentum-fhir-mcp-server](projects/the-momentum-fhir-mcp-server.md) | ● | · | · | · | · | ● | · | · | · | ● | · |
| [healthclawguardrails](projects/healthclawguardrails.md) | ● | ● | · | ● | ● | ● | ● | ● | ◐ | ● | · |
| [health-agent-environment](projects/health-agent-environment.md) | · | · | · | · | ● | ● | · | · | · | · | · |

What each column means: see `features` in [projects.json](data/projects.json).

## Other lists

- [awesome-healthcare-mcp-servers](https://github.com/rdmgator12/awesome-healthcare-mcp-servers) - For clinics and hospitals: billing, FHIR, compliance. Includes commercial services.
- [delx-wellness](https://github.com/davidmosiah/delx-wellness) - Registry of local connectors for wearables and food.
- [awesome-nutrition-tracking](https://github.com/jrhizor/awesome-nutrition-tracking) - Nutrition tracking software, not only MCP.

## Contribute

A project is missing, or an analysis is wrong? Open an issue or a pull request: see [CONTRIBUTING.md](CONTRIBUTING.md). Authors are welcome to correct the page of their project.

Kept by [biohack.it](https://github.com/hackingbiology/biohackit), an open source platform that is building its own MCP service.

## Licence

[CC0 1.0](LICENSE): text, data and scripts can be used by anybody for anything.
