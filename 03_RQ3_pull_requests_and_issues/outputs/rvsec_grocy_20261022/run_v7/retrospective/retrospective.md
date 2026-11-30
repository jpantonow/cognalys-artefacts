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

- **xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager** ended at `adjudication`
  - `adjudication:no_behavior_preserving_rule_compliant_replacement` — open `error_solutions/v2_artifacts/xyz.zedler.patrick.grocy.debug_64.apk/0_getTrustManager_adjudication.json`
    > The only apparent way to satisfy the generatedKeyStore predicate is to replace init(null) with an explicit KeyStore. That would alter the defaultTrustManager branch's platform-selected trust anchors, 

## New failure signatures

- `adjudication:no_behavior_preserving_rule_compliant_replacement` — 1 run(s)

## No longer seen when the same finding ran again

- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: `llm_budget_exhausted:the run has spent us$ <n>.<n> of its us$ <n>.<n> ceiling --max-cost no further model call is made` (last in run_research_medium; now ends at `adjudication`)

## Stage history of findings run before

- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: llm_budget_exhausted → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.3 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
