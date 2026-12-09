# The Specialist Advantage

**Scaling specialist intelligence through an open marketplace**

Telegraph Research · 9 December 2026

Telegraph is an open intelligence marketplace where specialist intelligence is independently evaluated, ranked and acquired on demand.

A small engineering team built Telegraph to test a different way of scaling intelligence: open participation, independent evaluation, competition and composition. We compared its performance with established language models across 299 requests, including 46 commercial workflows.

Independent providers supply models, APIs, datasets, SaaS capabilities and computational services. Evaluators measure the quality of intelligence for specific tasks. Providers are ranked on performance, and consumers pay for the intelligence they use.

Through one integration, a consumer specifies an objective. Telegraph identifies the intelligence required, acquires it from ranked providers, combines the findings and checks whether the result fulfils the request. Providers can sell the same intelligence across applications, and consumers can benefit from better-performing providers without changing their integrations.

Paid demand gives providers a reason to improve their performance and expand the range of intelligence available. As the marketplace grows, Telegraph can combine more specialist capabilities to address increasingly complex objectives. Its intelligence supply, evaluation and ranking, and orchestration can improve independently.

We call this architecture a Large Intelligence System (LIS). Its scale refers to the breadth and quality of intelligence available to the system and the complexity of objectives it can fulfil.

Telegraph was intentionally designed to minimise its internal computational and operational footprint. Existing SaaS products, APIs and specialist services can contribute capabilities without Telegraph having to develop that intelligence itself. Advances in model research can also benefit the marketplace.

This design offers the potential for shorter, less capital-intensive development cycles. External intelligence, inference, evaluation and network operation still incur costs. The benchmark measures delivery performance, not the relative cost of operating or developing frontier AI systems.

Telegraph’s recorded orchestration used Claude Sonnet 5.5. The experiments compare the intelligence delivered by complete systems under the stated conditions, rather than the reasoning ability of an individual model.

## Benchmark design

The workload contains 299 original consumer requests: 253 standard intelligence requests and 46 commercial workflows derived from the intelligence functionality of applications built on Telegraph. The commercial requests were selected from applications with relevant specialist supply to test whether their intelligence requirements could be fulfilled dynamically through a single request. The workload is not a representative sample of all tasks or industries.

| Execution | Date (2026) | Telegraph revision | Comparator configuration | Answer records |
|---|---|---|---|---:|
| Test 1 | 3–4 December | `72a252fb` (historical run identity) | Standalone inference | 1,196 |
| Test 2 | 5 December | `b1e8fefe` | Web-tool-enabled inference | 1,196 |
| Test 3 | 8 December | `334abcc8` | Standalone inference | 1,495 |
| Test 3 rerun | 9 December | `02a8a779` | Standalone inference | 1,495 |

Standalone comparisons measure Telegraph’s delivery against models operating through their inference APIs without external tools. Test 2 evaluates performance against model configurations with documented web tools. Telegraph uses its integrated specialist services. The arms do not necessarily have identical external data access. All 299 assigned requests per system remain in the denominators, including ordinary execution failures. Exact historical deployment and configuration evidence varies by execution.

## Results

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

Commercial fulfilment increased from 14 to 23 of 46 between Test 3 and the rerun, with unchanged commercial grading requirements. Ten workflows improved to full fulfilment and one fell below it. Standard fulfilment increased from 221 to 225, but 145 standard grading requirements changed, so the aggregate change is not a controlled quality improvement. The orchestration model remained the same. The comparison does not isolate the contribution of individual engineering changes or establish fixed provider and evaluation coverage.

The [category results](data/category_results.csv) include five standard capability domains, 13 request families and ten commercial domains. The [commercial mission matrix](data/commercial_missions.csv) retains all 46 workflows, including incomplete and unsuccessful outcomes. These are counts within the tested workload, not industry-wide performance estimates.

![Standard capability domains](figures/standard_domains_tools.png)

![Commercial domains](figures/commercial_domains_raw.png)

## Measurement and interpretation

Standard primary attainment is the `COMPLETE_USABLE` verdict. Commercial primary attainment is `FULLY_FULFILLED_ON_FACE`: all material deliverables judged usable from the answer, without an established material error. Factual verification and conditional decision correctness are assessed separately. Primary attainment is not a certification of every external fact. In the latest run, 154 Telegraph standard answers and two commercial answers met the stricter success criterion requiring verification of all applicable facts and at least one verified factual requirement.

The archived rubric and grading prompts are in [methodology/](methodology/). The original rubric document is labelled Test 2 only; subsequent grading used the recorded assessment framework, with some grading requirements revised between executions. The consolidated grades were generated using Opus 5.5 with sealed assessment records and unblinding. Numerical reconciliation is not independent substantive adjudication of factual correctness. Historical time windows, access differences, reference coverage and grading variations constrain cross-run interpretation. No generalisation to unseen requests, isolated ranking superiority or production readiness follows from these results.

### Economics and reliability

[Metrics](data/metrics.csv) include recorded cost bases, latency, verified outcomes and conditional decisions. Telegraph's recorded test-USDC charges to the payer exclude node inference and infrastructure; comparator costs use recorded gateway/token and applicable tool fees. These are not equivalent measures of full delivery cost. The latest commercial rerun recorded lower payer charges (3.39 to 2.54 test USDC), while median latency increased (105.9 to 123.9 seconds). No total-cost superiority is established. Recurring operating costs and development-cycle expenditure are not measured by these request-level charges.

![Telegraph latency](figures/telegraph_latency.png)

## Overall latest standalone result

![Overall comparative performance](figures/overall_comparisons.png)

In the latest standalone run, the combined count is 248/299 (82.9%) for Telegraph and 82/299 (27.4%) for Claude: approximately three times the fulfilment rate. The two suites use different primary verdicts; this is a descriptive count, not a general intelligence score.

## Reproduce the numerical results

Python 3; standard library only. From the repository root:

```sh
python3 reproduce.py
```

Expected final line:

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

## Independent evidence

The numerical dataset and script reproduce statistics from the consolidated grades. Full independent review additionally requires the original requests, full consumer-facing answers, grading requirements, assessments, contemporaneous references and execution configurations. These are not all included in the numerical dataset. Independent substantive review of the consolidated grades remains outstanding. No independent factual certification or total-cost comparison follows from numerical reproduction.

## Complete benchmark evidence

Explore all [299 original benchmark prompts](benchmark/REQUESTS.md),
5,382 delivered response records, individual assessments, assessment
requirements and available reference evidence across all four executions.

See the [benchmark documentation](benchmark/README.md) for the complete
dataset, execution configurations and verification instructions.

To verify the benchmark evidence and reproduce the results:

    python3 benchmark/verify.py
    python3 reproduce.py
