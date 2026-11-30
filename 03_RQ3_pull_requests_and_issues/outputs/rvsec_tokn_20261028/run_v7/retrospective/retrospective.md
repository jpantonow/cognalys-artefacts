# Retrospective: run_v7

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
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
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **me.diamondforge.tokn.debug_22.apk/decrypt** ended at `adjudication`
  - `adjudication:no behavior-preserving source edit can satisfy the reported decrypt-side randomized-source predicate: replacing the seri` — open `error_solutions/v2_artifacts/me.diamondforge.tokn.debug_22.apk/1_decrypt_adjudication.json`
    > The only direct rule-satisfying changes either replace the IV required to authenticate/decrypt the input or move IV generation from the provider to application code. Neither is a safe repair of this d

## New failure signatures

- `adjudication:no behavior-preserving source edit can satisfy the reported decrypt-side randomized-source predicate: replacing the seri` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 1.3 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.0 | 0 | 0 |
| external_research.research | 2 | 1 | 0.4 | 0 | 0 |
| external_research.synthesis | 2 | 1 | 0.2 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
