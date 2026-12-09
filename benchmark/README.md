# Benchmark evidence

The Specialist Advantage examines 299 intelligence requests, comprising 253 standard requests and 46 commercial workflows. The evidence here covers the four reported executions, including every recorded answer and assessment.

## Contents

| Path | Records |
|---|---:|
| `requests/{test}.jsonl` | 299 per execution; 1,196 records covering 299 distinct requests |
| `requirements/{test}.jsonl` | 1,196 case-specific assessment requirements and original integrity identifiers |
| `responses/{test}.jsonl` | 5,382 delivered response records, including eight HTTP 400 outcomes (two per execution) |
| `assessments/{test}.jsonl` | 5,382 original assessment records, including per-requirement verdicts, rationale and verification status |
| `references/{test}.jsonl` | 2,528 archived grading-reference entries across the four executions |
| `manifests/` | Execution descriptions, coverage, original seals, export checksums |

Each JSONL file contains one JSON object per line. Join requests, requirements and references using `case_id`, and responses and assessments using `case_id` and `system`, within each execution. The four execution identifiers are `t1`, `t2`, `t3` and `t3r`. The original rubric and grader instructions are in [`../methodology/`](../methodology/).

## Response and assessment provenance

Responses come from the archived grading packets via the assessment-evidence projection. Telegraph responses retain the answer, structured results, findings, warnings and other delivered information used in the assessment. The projection omits top-level miner IDs, endpoints, signal hashes, format and schema version fields, intent version and internal reasoning. All comparator answer text is preserved, including example API-key placeholders and a shortened public token address. No consumer-facing content was redacted in this export. The original assessment verdicts, requirement records and numerical results remain unchanged.

The original seals identify the archived grading workspaces. The publication export has its own file checksums; original answer hashes in the records identify the archived source answers, not the bytes of the exported response objects.

## Explore the benchmark

The [request catalogue](REQUESTS.md) lists all 299 original prompts. Open the JSONL files above to inspect the corresponding responses and assessments. The publication website provides a searchable, case-by-case comparison.

## Reading the references

Reference entries retain the original source descriptions, observation windows, limitations and candidate-label status. Standard proposed gold labels have not been human-approved; 43 standard cases have open review flags and 108 lack runtime reference captures per execution. The commercial references are case-author notes. Some references point to source material whose full contemporaneous body is not present. Twelve actual submitted Telegraph request files were missing from the Test 2 provenance review. The original benchmark request definitions remain present for all 299 cases. These distinctions matter when examining the factual judgements.

## Verify the results

From the repository root, using Python 3 with no external dependencies:

```sh
python3 benchmark/verify.py
python3 reproduce.py
```

The first command verifies export checksums and joins the evidence records to the existing numerical dataset. The second recalculates the reported statistics. The grading records and available references are supplied to support independent review of the delivered intelligence; semantic regrading is a separate activity.
