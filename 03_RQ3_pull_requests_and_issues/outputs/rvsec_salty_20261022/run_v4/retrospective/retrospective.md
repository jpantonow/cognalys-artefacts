# Retrospective: run_v4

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

- **com.vauth.salty.debug_2.apk/encode** ended at `crashed`
  - `crashed:runtimeerror: openai api http <n>` — open `error_solutions/solutions_tracking.json`
    > RuntimeError: OpenAI API HTTP 500: 

## New failure signatures

- `crashed:runtimeerror: openai api http <n>` — 1 run(s)
- `llm:call_failed:patch_planning` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 1.2 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.3 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.8 | 0 | 1 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
