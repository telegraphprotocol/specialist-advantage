# The Specialist Advantage

**Scaling specialist intelligence through an open marketplace**

Telegraph Research · 3–9 December 2026

Much of the intelligence needed to solve complex problems already exists. It is being developed by AI laboratories, researchers, software companies and specialists across the world.

A small engineering team built Telegraph to bring this intelligence together into a system that can grow and improve through an open marketplace. We call the resulting system a **Large Intelligence System (LIS)**. This research evaluates the intelligence it delivers against established language models.

[Synopsis](https://telegraphprotocol.com/specialist-advantage) · [Full research publication](https://telegraphprotocol.com/specialist-advantage/full-research) · [Benchmark evidence](benchmark/README.md) · [All 299 original prompts](benchmark/REQUESTS.md) · [Reproduce the results](#reproduce-the-numerical-results)

## Research at a glance

**299 unique requests · 5,382 assessed responses · 4 benchmark runs · 5 systems overall**

The latest standalone comparison, on 9 December 2026, measured how many of the 299 requests each system fulfilled. Telegraph's LIS had access to its marketplace; the comparator models ran without external tools.

| System | Requests fulfilled |
|---|---:|
| Telegraph (LIS) | **248/299 (82.9%)** |
| Claude Sonnet 5.5 | 82/299 (27.4%) |
| GPT 6.1 Terra | 70/299 (23.4%) |
| Kimi K2.5 | 58/299 (19.4%) |
| Gemini 2.5 Flash | 50/299 (16.7%) |

Telegraph fulfilled **225/253 standard requests (88.9%)** and **23/46 commercial workflows (50.0%)** in this run. It led the standard suite in all four runs; Claude led the commercial suite when comparator tools were enabled in Test 2 (29/46 against Telegraph's 17/46).

Fulfilment measures whether the requested intelligence was delivered under the assessment criteria. Factual verification is a separate measure. These results apply to the selected workload and documented execution conditions; they are not a general intelligence score.

## An open market for intelligence

Telegraph is an open marketplace where individuals, businesses and institutions can produce, sell and purchase specialist intelligence. Providers contribute using their own AI models, software, data, APIs and computing services.

Participation is also open to independent evaluators, who develop ways to measure how well providers perform different tasks. Providers are ranked on measured performance and earn money when their intelligence is purchased. Better performance can attract greater demand, giving providers a reason to improve and introduce new capabilities.

Consumers pay for what they use and benefit from improvements through the same connection to Telegraph. As the marketplace grows, both the intelligence available and the ability to identify the best intelligence can improve independently.

## Introducing the Large Intelligence System (LIS)

No single provider needs to be the best at everything. Different specialists may be strongest at different parts of a problem.

Through a single request, Telegraph identifies what is needed, selects specialists based on their measured performance, gathers independent findings in parallel where possible and brings them together. It checks whether the customer's request has been fulfilled, seeks additional intelligence where necessary and identifies remaining gaps.

By bringing the strengths of different specialists together through an open marketplace, Telegraph has built what we call a Large Intelligence System (LIS). Its scale comes from the range and quality of intelligence available to it, and what it can accomplish by combining capabilities.

LIS can grow in three ways:

- **Breadth:** Independent providers introduce intelligence from entirely new fields.
- **Quality:** Providers compete to deliver better intelligence, while evaluators improve how its quality is measured.
- **Complexity:** Combining specialist capabilities allows LIS to address increasingly complex problems.

Each new capability can add to what LIS can do individually and in combination with existing intelligence.

## Two ways to build intelligence

Developing new capabilities within frontier models can require research breakthroughs, years of experimentation, large-scale training and substantial computing investment. LIS can benefit from capabilities others have already developed without repeating the research, investment or training behind them.

| Dimension | Large Language Model (LLM) | Large Intelligence System (LIS) |
|---|---|---|
| **Quality** | Improve the model through research, training and testing. | Automatically select and combine the best-performing available intelligence. |
| **Speed of development** | Overcome research barriers, experiment and train. | Benefit from independently developed capabilities once integrated and evaluated. |
| **Development cost** | Fund research, specialist teams and model development. | Independent providers and evaluators undertake their own development. |
| **Computing resources** | Build and operate infrastructure to train and run the model. | Providers operate their own infrastructure; Telegraph maintains a lean core. |
| **Expansion** | Develop new capabilities within the model. | Independent participants introduce intelligence and evaluation across entire industries. |
| **Parallel development** | Research and engineering teams improve the model. | Providers, evaluators and Telegraph improve independently and simultaneously. |

This compares the development of frontier language models themselves with the development of LIS, not the features of tool-enabled consumer products.

## How a small team built a large system

Telegraph was deliberately designed to minimise the engineering, computing and operational resources needed to develop and run its core system.

Three independent sources contribute to LIS:

- **Providers** develop better intelligence and introduce new capabilities using their own technology, investment and infrastructure.
- **Evaluators** develop better ways to measure quality and identify the strongest providers for each task.
- **Telegraph** improves how its lean core finds, combines, checks and delivers intelligence.

All three can improve at the same time. Telegraph does not need to fund the research or operate the infrastructure behind every capability it acquires, or develop every method of evaluating those capabilities itself. As participation grows, development can extend far beyond the resources of Telegraph's own engineering team, creating the potential for faster expansion and lower internal development costs. LIS can improve even when the AI model coordinating the work remains unchanged.

External intelligence, inference, evaluation and network operation still incur costs. Total comparative development and operating costs were not measured.

## Progress across entire industries

When a frontier AI laboratory develops a better model, that model can also make LIS more capable once it is connected to the marketplace and evaluated. The same applies to advances in financial intelligence, cybersecurity, scientific research, enterprise software and other industries. Telegraph does not need to make every technological breakthrough itself to benefit from it.

People, businesses and countries can produce, sell and purchase intelligence using their own models, infrastructure and expertise. This opens a path towards greater AI sovereignty and gives locally developed AI access to a wider market.

Future research will explore how LIS can learn from its past results and evaluations to become better at using the intelligence available to it.

## Benchmark design

The workload contains 299 original consumer requests: 253 standard intelligence requests and 46 commercial workflows derived from the intelligence functionality of applications built on Telegraph. The commercial requests were selected from applications with relevant specialist supply to test whether their intelligence requirements could be fulfilled dynamically through a single request. The workload is not a representative sample of all tasks or industries.

| Execution | Date (2026) | Telegraph revision | Comparator configuration | Answer records |
|---|---|---|---|---:|
| Test 1 | 3–4 December | `72a252fb` (historical run identity) | Standalone inference | 1,196 |
| Test 2 | 5 December | `b1e8fefe` | Custom tools enabled | 1,196 |
| Test 3 | 8 December | `334abcc8` | Standalone inference | 1,495 |
| Test 3 rerun | 9 December | `02a8a779` | Standalone inference | 1,495 |

Standalone comparisons measure Telegraph’s delivery against models operating through their inference APIs without external tools. Test 2 enabled custom Brave search and HTTP retrieval for Claude and Kimi; Gemini used native Google Search and URL context. The custom harness recorded a six-round and twelve-tool-call limit, with a reported output cap of 8,000 tokens. Telegraph retained access to its marketplace and specialist services throughout. The recorded coordinating model was Claude Sonnet 5.5. See the [execution manifest](benchmark/manifests/executions.json) for exact recorded configurations. The arms do not necessarily have identical external data access. All 299 assigned requests per system remain in the denominators, including eight recorded HTTP 400 outcomes across the four runs (two per execution). Exact historical deployment and configuration evidence varies by execution.

## Results

### Combined fulfilment — 299 requests per system

| System | Test 1 (standalone) | Test 2 (custom tools) | Test 3 (standalone) | Test 3 rerun (standalone) |
|---|---:|---:|---:|---:|
| Telegraph (LIS) | **232 (77.6%)** | **244 (81.6%)** | **235 (78.6%)** | **248 (82.9%)** |
| Claude Sonnet 5.5 | 85 (28.4%) | 241 (80.6%) | 83 (27.8%) | 82 (27.4%) |
| GPT 6.1 Terra | — | — | 69 (23.1%) | 70 (23.4%) |
| Kimi K2.5 | 63 (21.1%) | 176 (58.9%) | 57 (19.1%) | 58 (19.4%) |
| Gemini 2.5 Flash | 44 (14.7%) | 128 (42.8%) | 44 (14.7%) | 50 (16.7%) |

Combined counts sum the standard and commercial primary attainment measures. They describe performance on this workload, not a general intelligence score.

### Standard intelligence — 253 requests per system

| System | Test 1 | Test 2 | Test 3 | Test 3 rerun |
|---|---:|---:|---:|---:|
| Telegraph | **216 (85.4%)** | **227 (89.7%)** | **221 (87.4%)** | **225 (88.9%)** |
| Claude Sonnet 5.5 | 75 (29.6%) | 212 (83.8%) | 73 (28.9%) | 72 (28.5%) |
| GPT 6.1 Terra | — | — | 63 (24.9%) | 61 (24.1%) |
| Kimi K2.5 | 59 (23.3%) | 172 (68.0%) | 54 (21.3%) | 56 (22.1%) |
| Gemini 2.5 Flash | 44 (17.4%) | 127 (50.2%) | 43 (17.0%) | 47 (18.6%) |

![Standard intelligence results](figures/standard_comparisons.png)

### Commercial intelligence — 46 workflows per system

| System | Test 1 | Test 2 | Test 3 | Test 3 rerun |
|---|---:|---:|---:|---:|
| Telegraph | **16 (34.8%)** | 17 (37.0%) | **14 (30.4%)** | **23 (50.0%)** |
| Claude Sonnet 5.5 | 10 (21.7%) | **29 (63.0%)** | 10 (21.7%) | 10 (21.7%) |
| GPT 6.1 Terra | — | — | 6 (13.0%) | 9 (19.6%) |
| Kimi K2.5 | 4 (8.7%) | 4 (8.7%) | 3 (6.5%) | 2 (4.3%) |
| Gemini 2.5 Flash | 0 (0.0%) | 1 (2.2%) | 1 (2.2%) | 3 (6.5%) |

![Commercial intelligence results](figures/commercial_comparisons.png)

A dash indicates that the model was not tested. These tables use the latest consolidated grading records; earlier provisional grading figures are not interchangeable with this series.

Telegraph led standard intelligence in all four executions. In Test 2 it fulfilled 15 more standard requests than the strongest tool-enabled comparator, Claude Sonnet 5.5, which led the commercial suite. In the latest standalone comparison, Telegraph fulfilled 225 standard requests and 23 commercial workflows.

### Progress and commercial relevance

![Observed progression](figures/telegraph_progression.png)

Commercial fulfilment increased from 14 to 23 of 46 between Test 3 and the rerun, with unchanged commercial grading requirements. Ten workflows improved to full fulfilment and one fell below it. Standard fulfilment increased from 221 to 225, but 145 standard grading requirements changed, so the aggregate change is not a controlled quality improvement. Among the 108 standard cases whose requirements remained unchanged, fulfilment moved from 87 to 86. The coordinating model remained the same (Claude Sonnet 5.5). The dates identify when the tests ran, not the duration of the development work. The comparison does not isolate the contribution of individual engineering changes or establish fixed provider and evaluation coverage.

The [category results](data/category_results.csv) include five standard capability domains, 13 request families and ten commercial domains. The [commercial mission matrix](data/commercial_missions.csv) retains all 46 workflows, including incomplete and unsuccessful outcomes. These are counts within the tested workload, not industry-wide performance estimates.

![Standard capability domains](figures/standard_domains_tools.png)

![Commercial domains](figures/commercial_domains_raw.png)

## Measurement and interpretation

Standard primary attainment is the `COMPLETE_USABLE` verdict. Commercial primary attainment is `FULLY_FULFILLED_ON_FACE`: all material deliverables judged usable from the answer, without an established material error. Factual verification and conditional decision correctness are assessed separately. Primary attainment is not a certification of every external fact. In the latest run, 154 Telegraph standard answers and two commercial answers met the stricter success criterion requiring verification of all applicable facts and at least one verified factual requirement.

| System | Standard verified successes | Commercial verified successes |
|---|---:|---:|
| Telegraph (LIS) | 154/253 | 2/46 |
| Claude Sonnet 5.5 | 49/253 | 2/46 |
| GPT 6.1 Terra | 52/253 | 5/46 |
| Kimi K2.5 | 40/253 | 0/46 |
| Gemini 2.5 Flash | 34/253 | 3/46 |

Latest standalone run. Strict success requires full fulfilment, verification of all applicable factual claims and at least one verified factual requirement. The commercial strict-success count for GPT is higher than Telegraph's.

The archived rubric and grading prompts are in [methodology/](methodology/). The original rubric document is labelled Test 2 only; subsequent grading used the recorded assessment framework, with some grading requirements revised between executions. The consolidated grades were generated using Opus 5.5 with sealed assessment records and unblinding. Numerical reconciliation is not independent substantive adjudication of factual correctness. Historical time windows, access differences, reference coverage and grading variations constrain cross-run interpretation. No generalisation to unseen requests, isolated ranking superiority or production readiness follows from these results.

### Economics and reliability

[Metrics](data/metrics.csv) include recorded cost bases, latency, verified outcomes and conditional decisions. Telegraph's recorded test-USDC charges to the payer exclude node inference and infrastructure; comparator costs use recorded gateway/token and applicable tool fees. These are not equivalent measures of full delivery cost. The latest commercial rerun recorded lower payer charges (3.39 to 2.54 test USDC), while median latency increased (105.9 to 123.9 seconds). Across the commercial runs on 8–9 December, recorded fulfilment rose by 64.3% (14 to 23 workflows), payer charges fell by 25.1%, charges per fulfilled workflow fell from 0.242 to 0.110 test USDC (54.4%), and median execution time increased by 17.0%.

| System | Recorded commercial charges (latest run) | Median commercial execution time |
|---|---:|---:|
| Telegraph (LIS) | 2.540 test USDC | 123.9s |
| Claude Sonnet 5.5 | $1.7075 | 25.4s |
| GPT 6.1 Terra | $0.4151 | 12.4s |
| Kimi K2.5 | $0.2016 | 12.5s |
| Gemini 2.5 Flash | $0.3384 | 17.0s |

Telegraph charges are test-USDC payer charges only; comparator figures are estimated USD usage charges. These are not equivalent cost components. No total-cost superiority is established. Recurring operating costs and development-cycle expenditure are not measured by these request-level charges.

![Telegraph latency](figures/telegraph_latency.png)

## Overall latest standalone result

![Overall comparative performance](figures/overall_comparisons.png)

In the latest standalone run, the combined count is 248/299 (82.9%) for Telegraph and 82/299 (27.4%) for Claude: approximately three times the fulfilment rate. The two suites use different primary verdicts; this is a descriptive count, not a general intelligence score.

## Reproduce the numerical results

Python 3; standard library only. From the repository root:

```sh
python3 benchmark/verify.py
python3 reproduce.py
```

The first command verifies the evidence export and its correspondence with the numerical dataset. Expected result:

```text
PASS: 5,382 evidence records match the numerical dataset; 2,528 archived reference entries; 8 non-200 executions retained.
```

Expected final line from `reproduce.py`:

```text
PASS: 5,382 rows; all aggregate, category, paired and progression checks. Descriptive intervals are supplied separately; this script does not independently regrade factual content.
```

| File | Contents |
|---|---|
| [case_results.csv](data/case_results.csv) | 5,382 case-level assessment records, requirement counts, execution measurements and source hashes |
| [metrics.csv](data/metrics.csv) | Aggregate outcome and execution statistics |
| [category_results.csv](data/category_results.csv) | Per-category, capability and domain results |
| [commercial_missions.csv](data/commercial_missions.csv) | All 46 commercial workflow outcomes |
| [paired_results.csv](data/paired_results.csv) | Matched outcomes and descriptive comparisons |
| [progression.csv](data/progression.csv) | Progression across executions and grading-requirement cohorts |
| [grade_changes.csv](data/grade_changes.csv) | Recorded assessment changes |
| [results.json](data/results.json) | Machine-readable results |
| [methodology/](methodology/) | Grading prompts, original rubric and schemas |
| [figures/](figures/) | PNG and SVG charts |

The script recalculates counts, paired outcomes, progression, recorded costs and latency from the case records; it does not run inference, rerun the benchmark or reproduce the semantic judgement of the grader. Descriptive intervals are supplied in the results and are not recomputed by this script.

## Independent evidence and limitations

The [benchmark evidence](benchmark/README.md) contains the original request definitions, delivered response records, case-specific assessment requirements, recorded assessments, available reference evidence and provenance manifests. The [request catalogue](benchmark/REQUESTS.md) lists all 299 unique prompts. The export retains the consumer-facing content assessed, with internal Telegraph metadata and reasoning omitted as documented in the evidence README.

The published evidence supports independent review, but it is not a complete archive of all original reference bodies or every historical execution input. Some contemporaneous reference bodies are missing. Standard reference labels remain proposed; 43 standard cases have open review flags and 108 lack runtime reference captures per execution. Twelve actual submitted Telegraph request files were missing from the Test 2 provenance review, although the original definitions of all 299 requests are present.

The benchmark measures the delivered intelligence of the complete LIS implementation, including marketplace access and its coordinating model. It does not isolate the contribution of individual components such as ranking, establish general superiority over frontier models, or establish production readiness. The scripts reproduce the recorded assessment statistics and export integrity; independent substantive factual reassessment remains separate.

[Synopsis](https://telegraphprotocol.com/specialist-advantage) · [Full research publication](https://telegraphprotocol.com/specialist-advantage/full-research) · [Benchmark evidence](benchmark/README.md) · [Original prompts](benchmark/REQUESTS.md)
