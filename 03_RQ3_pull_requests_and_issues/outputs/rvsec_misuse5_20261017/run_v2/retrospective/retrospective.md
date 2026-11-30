# Retrospective: run_v2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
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

- **de.danoeh.antennapod.debug_3120395.apk/getSystemTrustManager** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/de.danoeh.antennapod.debug_3120395.apk/0_getSystemTrustManager_evidence.json`
    > `create()` passes a null KeyStore to `getSystemTrustManager`, which forwards it to `TrustManagerFactory.init(KeyStore)`. Null cannot possess the CrySL rule's required `generatedKeyStore[keyStore]` pre
- **de.danoeh.antennapod.debug_3120395.apk/<init>** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/de.danoeh.antennapod.debug_3120395.apk/1__init_/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/de.danoeh.antennapod.debug_3120395.apk/1__init_/semantic_validation.json`

## Recurring across runs

- `adjudication:no_safe_fix` — 13 run(s)
- `generation:semantic:unintended_behavior_change` — 4 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 13 run(s)
- `generation:semantic:unintended_behavior_change` — 4 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 1 | 1.3 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 3.7 | 0 | 0 |
| code_generation.coordinated_file | 8 | 0 | 3.6 | 0 | 0 |
| evidence_extraction | 4 | 1 | 2.3 | 0 | 0 |
| external_research.research | 6 | 4 | 0.6 | 0 | 0 |
| external_research.synthesis | 6 | 4 | 0.3 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |
| patch_planning | 2 | 0 | 0.5 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 1.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
