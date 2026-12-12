# The Specialist Advantage

**Scaling intelligence through an open marketplace**

Telegraph Research · 3–9 December 2026

Telegraph is an open intelligence marketplace where people and businesses can produce, sell and purchase specialist intelligence. Providers compete on independently measured performance. Consumers pay only for what they use and gain access to new and better capabilities through one integration.

By selecting and combining specialist intelligence, Telegraph has built a Large Intelligence System (LIS) that can grow in breadth, quality and complexity. This research evaluates the intelligence LIS delivers against established language models.

[Research synopsis](https://telegraphprotocol.com/specialist-advantage) · [Evidence browser](https://telegraphprotocol.com/specialist-advantage/benchmark-evidence) · [Original prompts](benchmark/REQUESTS.md) · [Quick start](#quick-start)

## Findings

299 unique requests · 5,382 assessed responses · four benchmark runs · five systems overall.

### Overall fulfilment (299 requests)

| System | 3–4 Dec | 5 Dec¹ | 8 Dec | 9 Dec |
|---|---:|---:|---:|---:|
| Telegraph (LIS) | 232/299 (77.6%) | 244/299 (81.6%) | 235/299 (78.6%) | 248/299 (82.9%) |
| Claude Sonnet 5.5 | 85/299 (28.4%) | 241/299 (80.6%) | 83/299 (27.8%) | 82/299 (27.4%) |
| GPT 6.1 Terra | — | — | 69/299 (23.1%) | 70/299 (23.4%) |
| Kimi K2.5 | 63/299 (21.1%) | 176/299 (58.9%) | 57/299 (19.1%) | 58/299 (19.4%) |
| Gemini 2.5 Flash | 44/299 (14.7%) | 128/299 (42.8%) | 44/299 (14.7%) | 50/299 (16.7%) |

### Standard intelligence (253 requests)

| System | 3–4 Dec | 5 Dec¹ | 8 Dec | 9 Dec |
|---|---:|---:|---:|---:|
| Telegraph (LIS) | 216/253 (85.4%) | 227/253 (89.7%) | 221/253 (87.4%) | 225/253 (88.9%) |
| Claude Sonnet 5.5 | 75/253 (29.6%) | 212/253 (83.8%) | 73/253 (28.9%) | 72/253 (28.5%) |
| GPT 6.1 Terra | — | — | 63/253 (24.9%) | 61/253 (24.1%) |
| Kimi K2.5 | 59/253 (23.3%) | 172/253 (68.0%) | 54/253 (21.3%) | 56/253 (22.1%) |
| Gemini 2.5 Flash | 44/253 (17.4%) | 127/253 (50.2%) | 43/253 (17.0%) | 47/253 (18.6%) |

### Commercial intelligence (46 workflows)

| System | 3–4 Dec | 5 Dec¹ | 8 Dec | 9 Dec |
|---|---:|---:|---:|---:|
| Telegraph (LIS) | 16/46 (34.8%) | 17/46 (37.0%) | 14/46 (30.4%) | 23/46 (50.0%) |
| Claude Sonnet 5.5 | 10/46 (21.7%) | 29/46 (63.0%) | 10/46 (21.7%) | 10/46 (21.7%) |
| GPT 6.1 Terra | — | — | 6/46 (13.0%) | 9/46 (19.6%) |
| Kimi K2.5 | 4/46 (8.7%) | 4/46 (8.7%) | 3/46 (6.5%) | 2/46 (4.3%) |
| Gemini 2.5 Flash | 0/46 (0.0%) | 1/46 (2.2%) | 1/46 (2.2%) | 3/46 (6.5%) |

¹ External tools available to comparator models. The other runs use standalone inference. Telegraph retained marketplace access throughout. A dash indicates not tested.

Telegraph led the standard tests in all four runs. Claude led the commercial workflows in the 5 December comparison with external tools. Between the two final standalone executions, commercial fulfilment rose from 14 to 23 workflows with unchanged commercial requirements. Recorded test payer charges fell from 3.39 to 2.54 test USDC; median commercial delivery time increased from 105.9 to 123.9 seconds. These are observations between executions, not a measured rate of improvement or comparative total cost.

![Comparative fulfilment across all four runs](figures/overall_comparisons.png)

## How LIS grows

Specialist providers improve intelligence, independent evaluators improve how quality is measured, Telegraph improves how intelligence is delivered, and advances in language and reasoning models can strengthen the system. All four can advance independently and simultaneously. As the marketplace grows, LIS can become more capable, creating greater consumer value and paid demand that encourage further participation and development.

## Research and evidence

The main report, technical appendix and industry profiles are available through the [research publication](https://telegraphprotocol.com/specialist-advantage). The appendix documents all experimental configurations, the assessment definitions and limitations, detailed comparative results and cost boundaries. Fulfilment and factual verification are distinct measurements. The [evidence archive](benchmark/README.md) retains original requests, delivered responses, recorded assessments and available references. Some historical reference bodies are missing; 145 standard assessment requirements changed between the final two runs.

## Reproduce the numerical results

Python 3, standard library only. From the repository root:

```sh
python3 benchmark/verify.py
python3 reproduce.py
```

The first script checks the published evidence export. The second reproduces recorded counts, paired outcomes, progression, costs and latency from the supplied records. Neither independently regrades factual content.

| File | Contents |
|---|---|
| [case_results.csv](data/case_results.csv) | 5,382 case-level records and source hashes |
| [metrics.csv](data/metrics.csv) | All aggregate assessment and delivery measures |
| [category_results.csv](data/category_results.csv) | Capability, request-type and field results |
| [commercial_missions.csv](data/commercial_missions.csv) | All 46 commercial workflow outcomes |
| [paired_results.csv](data/paired_results.csv) | Matched outcomes and descriptive comparisons |
| [progression.csv](data/progression.csv) | Changes across executions by requirement group |
| [grade_changes.csv](data/grade_changes.csv) | Recorded assessment changes |
| [results.json](data/results.json) | Machine-readable consolidated results |
| [methodology/](methodology/) | Original rubric, grader prompts and schemas |
| [figures/](figures/) | Charts in PNG and SVG |

The original rubric was scoped to Test 2; the consolidated series uses the recorded framework. Results relate to the selected workload and documented configurations, not a general intelligence score. They do not isolate the contribution of individual components or establish total-cost superiority.

## Quick start

The repository supports three separate operations: reproduce the published numerical results, independently regrade archived answers, and submit the original requests to another model. The latter two create new experiments; they do not overwrite the published research.

### 1. Reproduce the published results

No model, API key or third-party Python dependencies required. Clone the repository and run:

```sh
git clone https://github.com/telegraphprotocol/specialist-advantage.git
cd specialist-advantage
python3 benchmark/verify.py
python3 reproduce.py
```

This checks the evidence export and reconciles the recorded numerical results across all 5,382 assessments. See [numerical reproduction](#reproduce-the-numerical-results) for the scope of the checks.

### 2. Independently regrade the archived responses

Requires Python 3.10+ and an OpenAI-compatible Chat Completions endpoint. Install the optional dependency and preview all archived grading packets without inference:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-regrade.txt
python3 regrade.py --test all --dry-run
```

Configure your evaluator using your provider's endpoint, model ID and API key (set the key securely in your environment; never commit it). There is no default model. The historical manifest identifies Claude Opus 5.5 as the original assessor.

```sh
export SA_BASE_URL='https://api.openai.com/v1'
export SA_MODEL='YOUR_MODEL_ID'
# Set SA_API_KEY securely in your environment before executing.
```

Start with one matched request (five archived answers), then run the latest complete execution if desired:

```sh
python3 regrade.py --test t3r --case CH01 --execute --out runs/smoke
python3 regrade.py --test t3r --execute --out runs/latest --workers 2
```

To regrade all four executions, use `python3 regrade.py --test all --execute --out runs/full --workers 2`. The runner applies the archived rubric, locked requirements, grading instructions and available historical references, validates new assessments, and writes separate comparison results. Live inference incurs provider charges; missing historical evidence remains flagged. Independent grades may differ from the published assessments.

### 3. Run the original requests against another standalone model

Configure the candidate model using the same environment variables above, then run:

```sh
python3 run_benchmark.py --test t3r --dry-run
python3 run_benchmark.py --test t3r --case CH01 --execute --out runs/candidate-smoke
python3 run_benchmark.py --test t3r --execute --out runs/candidate --workers 2
```

This submits the original request strings to the selected standalone model and records its answers. It does not recreate the historical tool-enabled environment or automatically grade new responses; time-sensitive claims require fresh reference evidence.

See [REGRADING.md](REGRADING.md) for all configuration options, Windows setup, local endpoints, cost controls, resumption, outputs and scientific limitations.
