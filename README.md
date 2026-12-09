# The Specialist Advantage

**Scaling specialist intelligence through an open marketplace**

Telegraph Research · 9 December 2026

Telegraph is an open intelligence marketplace where specialist intelligence is independently evaluated, ranked and acquired on demand.

Telegraph was built by a small engineering team on the premise that intelligence can scale through open participation, independent evaluation, competition and composition. We tested this approach against established language models across 299 intelligence requests, including 46 commercial workflows.

## Telegraph

Independent providers supply models, APIs, datasets, SaaS capabilities and computational services. Evaluators measure the quality of intelligence for specific tasks. Providers are ranked on performance, and consumers pay for the intelligence they use.

Through one integration, a consumer specifies an objective. Telegraph identifies the intelligence required, acquires it from ranked providers, combines the findings and checks whether the result fulfils the request. Providers can sell the same intelligence across applications, and consumers can benefit from better-performing providers without changing their integrations.

Paid demand gives providers a reason to improve their performance and expand the range of intelligence available. As the marketplace grows, Telegraph can combine more specialist capabilities to address increasingly complex objectives. Its intelligence supply, evaluation and ranking, and orchestration can improve independently.

We call this architecture a Large Intelligence System (LIS). Through its marketplace, Telegraph can continuously expand the intelligence available to it and combine specialist capabilities to fulfil increasingly complex objectives.

Telegraph was intentionally designed to minimise its computational and operational footprint. Intelligence providers develop and operate their own capabilities, allowing Telegraph to expand its intelligence coverage without developing those capabilities internally.

Existing models, SaaS products, APIs, datasets and specialist services can all contribute intelligence to the marketplace. Improvements across these industries can directly benefit Telegraph.

This reduces the internal development required to expand intelligence coverage. Combined with independently improving orchestration, specialist supply, evaluation and ranking, the architecture allows Telegraph to pursue faster, more capital-efficient development cycles.

## Benchmark design

The benchmark covers 253 standard intelligence requests and 46 commercial workflows derived from applications built on Telegraph. The commercial workflows were selected from applications with relevant specialist intelligence available through the marketplace.

Tests 1, 3 and the rerun compare Telegraph with standalone language models. Test 2 has custom tools enabled for the competing models. Telegraph used its integrated specialist providers, with Claude Sonnet 5.5 as its recorded orchestration model. External data access therefore differs between systems. The experiments compare end-to-end intelligence delivery under the stated conditions.

| Execution | Date (2026) | Telegraph revision | Model and tool configuration | Answer records |
|---|---|---|---|---:|
| Test 1 | 3–4 December | `72a252fb` (historical run identity) | Standalone inference | 1,196 |
| Test 2 | 5 December | `b1e8fefe` | Custom tools enabled | 1,196 |
| Test 3 | 8 December | `334abcc8` | Standalone inference | 1,495 |
| Test 3 rerun | 9 December | `02a8a779` | Standalone inference | 1,495 |

All 299 requests per system remain in the denominators, including execution failures. The comparison with custom tools enabled has not been repeated on the latest revision. Exact deployment and configuration evidence varies by execution.

## Results

### Standard intelligence — 253 requests per system

| System | Test 1 | Test 2 | Test 3 | Test 3 rerun |
|---|---:|---:|---:|---:|
| Telegraph | **216 (85.4%)** | **227 (89.7%)** | **221 (87.4%)** | **225 (88.9%)** |
| Claude Sonnet 5.5 | 75 (29.6%) | 212 (83.8%) | 73 (28.9%) | 72 (28.5%) |
| GPT 6.1 Terra | — | — | 63 (24.9%) | 61 (24.1%) |
| Kimi K2.5 | 59 (23.3%) | 172 (68.0%) | 54 (21.3%) | 56 (22.1%) |
| Gemini 2.5 Flash | 44 (17.4%) | 127 (50.2%) | 43 (17.0%) | 47 (18.6%) |

![Standard requests fulfilled, all four executions](figures/standard_comparisons.png)

### Commercial intelligence — 46 workflows per system

| System | Test 1 | Test 2 | Test 3 | Test 3 rerun |
|---|---:|---:|---:|---:|
| Telegraph | **16 (34.8%)** | 17 (37.0%) | **14 (30.4%)** | **23 (50.0%)** |
| Claude Sonnet 5.5 | 10 (21.7%) | **29 (63.0%)** | 10 (21.7%) | 10 (21.7%) |
| GPT 6.1 Terra | — | — | 6 (13.0%) | 9 (19.6%) |
| Kimi K2.5 | 4 (8.7%) | 4 (8.7%) | 3 (6.5%) | 2 (4.3%) |
| Gemini 2.5 Flash | 0 (0.0%) | 1 (2.2%) | 1 (2.2%) | 3 (6.5%) |

![Commercial workflows fulfilled, all four executions](figures/commercial_comparisons.png)

A dash indicates that the model was not tested. These tables use the combined benchmark results; earlier provisional figures are not interchangeable with this series.

Telegraph led standard intelligence fulfilment in all four executions. In Test 2 it fulfilled 15 more standard requests than the strongest comparator with custom tools enabled, Claude Sonnet 5.5, which led the commercial suite. In the latest standalone comparison, Telegraph fulfilled 225 standard requests and 23 commercial workflows.

### Combined result

![Combined fulfilment per execution, out of 299](figures/overall_comparisons.png)

In the latest standalone run, Telegraph fulfilled 248/299 requests (82.9%) and Claude fulfilled 82/299 (27.4%): approximately three times as many. The combined count uses the respective fulfilment criteria for both suites.

## Improvement over time

![Observed commercial progression: requests gained and lost between executions](figures/telegraph_progression.png)

Commercial fulfilment increased from 14 to 23 of 46 between Test 3 and the rerun, using the same recorded orchestration model and unchanged commercial assessment requirements. Ten workflows moved to fulfilled and one fell below it.

Standard fulfilment increased from 221 to 225. Of the 253 standard requests, 145 had revised assessment requirements; the remaining 108 provide a matched comparison under identical requirements.

## Industry performance

The [category results](data/category_results.csv) cover five standard capability domains, 13 request families and ten commercial domains. The [commercial mission matrix](data/commercial_missions.csv) retains all 46 workflows, including incomplete and unsuccessful outcomes. Results are reported by domain, with the corresponding number of requests.

![Standard capability domains, Test 2 (custom tools enabled)](figures/standard_domains_tools.png)

![Commercial domains, Test 3 rerun](figures/commercial_domains_raw.png)

## Delivery economics

Telegraph's recorded charges are test USDC charged to the payer, excluding node inference and infrastructure. The other models' recorded costs estimate model usage and applicable tool fees. These figures represent different cost components. The [metrics](data/metrics.csv) include the recorded cost bases, latency, verified outcomes and conditional decisions.

Between the two latest commercial runs, recorded payer charges fell from 3.39 to 2.54 test USDC (25.1%), while median latency increased from 105.9 to 123.9 seconds.

![Commercial median latency, all four executions](figures/telegraph_latency.png)

## Methodology

Fulfilment measures whether the answer delivers the required intelligence to a usable standard. Verified success additionally requires all applicable factual requirements to be verified, with at least one factual requirement verified. Standard fulfilment is the `COMPLETE_USABLE` verdict. Commercial workflow fulfilment is `FULLY_FULFILLED_ON_FACE`: all material deliverables judged usable from the answer, with no established material error. Fulfilled workflows were not all independently verified: in the latest run, 154 Telegraph standard answers and two commercial answers met the verified-success criterion. Conditional decision correctness is assessed separately.

Claude Opus 5.5 assessed answers under rubric v1.0 using requirements established before grading, blinded answer identifiers, sealed grade records and subsequent unblinding. These classifications are produced by the grader. The archived rubric and grading prompts are in [methodology/](methodology/). The rubric was originally scoped to Test 2 and applied to the combined series.

### Research limitations

The benchmark reuses the same 299 original requests across four executions. Observation dates, tool availability and some assessment requirements differ between executions.

All 46 commercial assessment requirements remained unchanged between the latest two runs. Of the 253 standard requests, 145 had revised assessment requirements. The remaining 108 provide a matched comparison under identical requirements.

Reference coverage is incomplete for some requests. Standard reference labels remain proposed, with 43 flagged for review and 108 lacking contemporaneous captures per run. Twelve actual submitted Telegraph request files are missing from Test 2 provenance.

The experiments measure end-to-end system performance. Separate experiments would be required to measure the individual contributions of provider selection, ranking and orchestration.

## Reproduce the results

Python 3; standard library only. From the repository root:

```sh
python3 reproduce.py
```

Expected final line:

```text
PASS: 5,382 rows; all aggregate, category, paired and progression checks. Descriptive intervals are supplied separately; this script does not independently regrade factual content.
```

The script recalculates counts, paired outcomes, progression, recorded costs and latency from the case records.

| File | Contents |
|---|---|
| [case_results.csv](data/case_results.csv) | 5,382 case-level assessment records, requirement counts, execution measurements and source hashes |
| [metrics.csv](data/metrics.csv) | Aggregate outcome and execution statistics |
| [category_results.csv](data/category_results.csv) | Per-category, capability and domain results |
| [commercial_missions.csv](data/commercial_missions.csv) | All 46 commercial workflow outcomes |
| [paired_results.csv](data/paired_results.csv) | Head-to-head results and descriptive comparisons |
| [progression.csv](data/progression.csv) | Progression across executions and assessment-requirement groups |
| [grade_changes.csv](data/grade_changes.csv) | Recorded assessment changes |
| [results.json](data/results.json) | Machine-readable results |
| [methodology/](methodology/) | Grading prompts, original rubric and schemas |
| [figures/](figures/) | Charts |

## Complete benchmark evidence

Explore all [299 original benchmark prompts](benchmark/REQUESTS.md),
5,382 delivered response records, individual assessments, assessment
requirements and available reference evidence across all four executions.

See the [benchmark documentation](benchmark/README.md) for the complete
dataset, execution configurations and verification instructions.

To verify the benchmark evidence and reproduce the results:

    python3 benchmark/verify.py
    python3 reproduce.py

## Evidence access

The accompanying datasets and reproduction script allow readers to recalculate the reported benchmark statistics from 5,382 assessed answers. Independent review of the individual assessments also requires the original requests, delivered answers, assessment requirements and reference evidence. These materials are not all included in the current repository.

Independent substantive review of the combined assessments is outstanding. Numerical reproducibility alone is not full independent assessment.
