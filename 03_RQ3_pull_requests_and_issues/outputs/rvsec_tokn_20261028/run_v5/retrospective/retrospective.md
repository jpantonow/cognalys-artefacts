# Retrospective: run_v5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 0 |
| cause_confirmed | 0 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `invalid` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **me.diamondforge.tokn.debug_22.apk/encrypt** ended at `crashed`
  - `crashed:timeouterror: openai request timed out after <n>s: background response resp_<n>f<n>aa<n>edabfcb<n>ae<n>af<n>efab<n>d<n>f` — open `error_solutions/solutions_tracking.json`
    > TimeoutError: OpenAI request timed out after 600s: background response resp_02f0aa35edabfcb3006ae5af3efab087d19f503cf57b86d4a4 was still queued after 601s

## New failure signatures

- `crashed:timeouterror: openai request timed out after <n>s: background response resp_<n>f<n>aa<n>edabfcb<n>ae<n>af<n>efab<n>d<n>f` — 1 run(s)
- `llm:call_failed:evidence_extraction` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| evidence_extraction | 2 | 0 | 10.7 | 0 | 1 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
