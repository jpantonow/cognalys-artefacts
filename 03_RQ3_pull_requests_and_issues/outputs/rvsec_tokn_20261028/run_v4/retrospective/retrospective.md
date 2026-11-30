# Retrospective: run_v4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **me.diamondforge.tokn.debug_22.apk/encrypt** ended at `repair`
  - `build:gradle_return_code_<n>` — open `application_results/build_validation/ba5c9f8904ed/patched_tests/logs/projects/758cab8883.log`
    > gradle_return_code_1
  - `repair:repair_violates_semantic_gates` — open `application_results/validation_fixes/ba5c9f8904ed_validation_fix.json`
    > repair_violates_semantic_gates:TEST_PLACED_IN_UNRELATED_FILE: core/security/src/test/java/me/diamondforge/tokn/security/vault/VaultManagerTest.kt does not cover KeystoreManager | Create a dedicated te

## New failure signatures

- `repair:repair_violates_semantic_gates` — 1 run(s)

## Recurring across runs

- `build:gradle_return_code_<n>` — 5 run(s)

## Reappeared after being absent

- `build:gradle_return_code_<n>` — 5 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.9 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 1.4 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.1 | 0 | 0 |
| external_research.research | 2 | 0 | 1.9 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 0.6 | 0 | 0 |
| patch_planning | 1 | 0 | 0.2 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.0 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.4 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.4 | 0 | 0 |
| validation_fix.compiler_repair | 1 | 0 | 0.7 | 0 | 0 |
| validation_fix.compiler_repair.correction | 1 | 0 | 1.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
