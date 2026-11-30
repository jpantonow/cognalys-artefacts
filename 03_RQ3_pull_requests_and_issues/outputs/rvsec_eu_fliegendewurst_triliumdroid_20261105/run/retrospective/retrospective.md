# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 50% |
| abstentions | 1 | 50% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **eu.fliegendewurst.triliumdroid.debug_24.apk/systemDefault** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/eu.fliegendewurst.triliumdroid.debug_24.apk/0_systemDefault_evidence.json`
    > The factory receives a null KeyStore, so the rule's generatedKeyStore predicate is not satisfied. The source and detector report establish the null initialization; they do not establish a failure to l
- **eu.fliegendewurst.triliumdroid.debug_24.apk/invokeSuspend** ended at `validated`

## Recurring across runs

- `adjudication:no_safe_fix` — 14 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.8 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.9 | 0 | 0 |
| external_research.research | 4 | 1 | 2.0 | 0 | 0 |
| external_research.synthesis | 4 | 1 | 1.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0.6 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
