# Independent regrading and new model execution

The archived research and its published results are unchanged. The optional runner enables **new model-based semantic assessments of the released consumer-visible answers**, not regeneration of the original evaluator's judgement or independent certification of every factual claim.

## 1. Numerical reproduction (no model, credentials or dependencies)

From the repository root, using Python 3:

```sh
python3 benchmark/verify.py
python3 reproduce.py
```

These are the existing scripts. They reconcile the original evidence and reported counts, categories, paired outcomes, progression, costs and latency. They do not independently regrade or regenerate every research artifact.

## 2. Independently regrade archived answers

Use Python 3.10+ and an OpenAI-compatible Chat Completions endpoint. Install the optional JSON Schema validator in an isolated environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-regrade.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

Preview without any inference, API credentials or output files:

```sh
python3 regrade.py --test all --dry-run
```

The full archive contains 5,382 delivered records, including eight HTTP 400 outcomes, across four executions. By default, the runner selects every recorded system in the specified execution. It never silently drops failed original answers. The dry run verifies the published archive, validates the locked requirement contracts, reports packet sizes and flags missing historical references.

Set the endpoint, model and API credential using your own provider settings. There is intentionally no default evaluator model and no bundled API key. The historical manifest names Claude Opus 5.5 as the original assessor; it is not automatically invoked.

```sh
export SA_BASE_URL='https://api.openai.com/v1'
export SA_MODEL='YOUR_MODEL_ID'
# Set SA_API_KEY securely in your shell or secret manager; do not commit it.
```

For a local unauthenticated OpenAI-compatible server, pass `--base-url http://127.0.0.1:8000/v1 --no-auth --model YOUR_MODEL_ID` instead. For other vendors use their compatible API or a compatible gateway. Native provider-specific APIs and special reasoning parameters are not implemented. Ensure your endpoint accepts system/user messages, non-streaming completions and the selected token-limit parameter. Use `--token-parameter max_completion_tokens` instead of `max_tokens` where required. `--json-mode` is optional and requires endpoint support. The local schema validator always runs regardless.

Start with a small matched group (five archived answers for CH01 in t3r):

```sh
python3 regrade.py --test t3r --case CH01 --execute --out runs/smoke
```

Regrade the latest full execution (1,495 answers):

```sh
python3 regrade.py --test t3r --execute --out runs/latest --workers 2
```

Regrade all four executions (5,382 answers):

```sh
python3 regrade.py --test all --execute --out runs/full --workers 2
```

Filters: `--suite standard|commercial`, repeat `--case CASE_ID`, or repeat `--system CLAUDE|GEMINI|GPT|KIMI|TELEGRAPH`. Prefer matched groups across all systems when comparing performance. Selecting only Telegraph is useful for diagnostic review but is not a matched independent comparison.

### Costs, resumption and failures

All live requests require explicit `--execute`. An entire run can incur substantial costs. No pricing assumptions or hard monetary guarantees are built in. Use `--max-requests 5` to attempt only five selected records per invocation, `--max-output-tokens` to limit generated tokens and `--workers` to control concurrency. The default is one worker and zero retries. `--retries N` permits additional attempts on transient errors and may incur extra charges; the request limit counts records attempted, not HTTP attempts. Use provider-side spending limits for a financial cap. Large packets require an evaluator with adequate input context plus output capacity; no packet is truncated or split by this runner. Input size in bytes is reported, not a token estimate.

Rerun the same command with the same output directory to resume. Successful records are validated and skipped; missing or failed records are attempted again. Changes to model configuration, selected packets or hashed source files require a new directory. Worker count and per-invocation request limit can change during resumption. A stale `.lock` after an interrupted process must be removed manually only after confirming that no process is active. The original archive is never overwritten.

Exit codes: `0` complete selected coverage (or successful dry run); `2` incomplete selected coverage; `1` configuration/validation failure (argument-parser usage errors may also exit `2`). Model refusals, malformed JSON, unknown IDs, inconsistent grades, context errors and truncated evaluator responses are not converted into benchmark failures or fabricated grades; they remain unresolved execution records.

### Output

- `manifest.json`: exact selection, packet fingerprints, source file hashes, endpoint and requested model configuration; no credential values.
- `records/*.json`: validated independent assessments, raw accepted assessment text, provenance flags, model response metadata and provider-reported usage when available. Original response hashes refer to archival source records; packet hashes identify the public input actually sent.
- `errors/*.json`: unresolved transport or assessment validation errors, separate from the original HTTP failure records. Invalid raw outputs are not retained.
- `comparison.json`: matched old/new metrics and case/requirement-level changes, separately covering delivery, usable fulfilment, factual verification and commercial policy. Incomplete runs report only the actual assessed subset, with selected denominators and missing counts; never interpret a partial subset as a full benchmark score.

### Scientific boundaries

The runner supplies the original stage-2 grader instructions, archived rubric, unchanged per-execution locked contract, exact released consumer output, available references and original observation window. It does not expose the original assessment or explicit system label to the evaluator; brand names, output format and citations can still reveal identity (imperfect blinding). No tools are attached. A model must not use current data as historical evidence, treat proposed labels as verified truth or award credit for internal work. Some reference bodies are unavailable: the archive documents 108 standard cases without runtime captures and 43 with open review flags per execution, as well as author-note commercial references. Automated regrading does not repair these gaps or establish historical ground truth. Twelve submitted Telegraph request files were missing from Test 2 provenance; the original benchmark request strings are present. The original rubric was scoped to Test 2, and the runner uses the recorded framework and each execution's own locked contract, rather than relocking requirements.

The JSON Schema and consistency checks are mechanical safeguards, not proof of semantic correctness. In particular, evidence citations and independent arithmetic still require review. The case verdict is not derived solely from per-requirement credits: a commercial degraded outcome can remain degraded. Review disagreements using the original independent audit instructions before drawing conclusions. A new evaluator's results should be published separately with model version, configuration, selected coverage and evidence limitations; never replace the sealed historical assessments.

## 3. Run original requests against a new standalone model

```sh
python3 run_benchmark.py --test t3r --dry-run
python3 run_benchmark.py --test t3r --case CH01 --execute --out runs/candidate-smoke
python3 run_benchmark.py --test t3r --execute --out runs/candidate --workers 2
```

Use the same model settings as above. This submits the exact original request strings to a configured standalone endpoint without injecting acceptance criteria, grading requirements, reference evidence or a custom system prompt. It records consumer answer text, fresh observation windows, model metadata and usage, including nonempty token-limited answers (`finish_reason=length`). Transport failures and refusals are logged separately; incomplete runs do not silently shrink the selected denominator. It does **not** recreate the original tool-enabled comparator configuration, native Telegraph request bodies, historical observations or inference harness. It does not automatically score newly generated responses: time-sensitive cases require contemporaneous reference capture and a separately documented grading protocol before a defensible new comparison. The historical regrader intentionally accepts only archived answers.

## 4. Offline tests

```sh
python3 -m unittest discover -s tests -v
```

Tests use synthetic mock grades and a local HTTP server; they do not call a real evaluator or produce research findings. They check all 5,382 packet joins, original numerical metric reconciliation, identity and requirement validation, incomplete outputs, HTTP errors, candidate exact-request submission, resumption and matched comparison coverage. A live provider smoke test is required to confirm provider-specific compatibility and actual semantic assessment quality.
