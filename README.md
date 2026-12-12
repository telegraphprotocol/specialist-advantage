# The Specialist Advantage

**Scaling intelligence through an open marketplace**

Telegraph Research · 3–9 December 2026

Telegraph is an open intelligence marketplace where people and businesses can produce, sell and purchase specialist intelligence. Providers compete on independently measured performance. Consumers pay only for what they use and gain access to new and better capabilities through one integration.

By selecting and combining specialist intelligence, Telegraph has built a Large Intelligence System (LIS) that can grow in breadth, quality and complexity. This research evaluates the intelligence LIS delivers against established language models.

[Research synopsis](https://telegraphprotocol.com/specialist-advantage) · [Evidence browser](https://telegraphprotocol.com/specialist-advantage/benchmark-evidence) · [Original prompts](benchmark/REQUESTS.md)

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

## Independent semantic regrading

The optional [research runners](REGRADING.md) allow independent model-based regrading of the archived responses using the original locked contracts, rubric, grading instructions and available historical references, or submission of the original request strings to a new standalone model. These are new experiments, separate from the published assessments. Preview the complete archive without inference using `python3 regrade.py --test all --dry-run` after installing the optional validation dependency. See the [runner documentation](REGRADING.md) for model configuration, limitations and reproducibility instructions.
