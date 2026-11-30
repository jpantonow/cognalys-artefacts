# Retrospective: run_research_medium

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 1 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.vauth.salty.debug_2.apk/deriveKey** ended at `generation`
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/com.vauth.salty.debug_2.apk/0_deriveKey/semantic_validation.json`
    > the key material still comes from GCM_TAG_LENGTH_BITS, the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as public as 
- **com.vauth.salty.debug_2.apk/encode** ended at `generated`
  - `build:not_run` — open `application_results/execution_report.json`
    > the solution was applied but no build validation is recorded for it

## New failure signatures

- `build:not_run` — 1 run(s)
- `generation:semantic:constant_key_material_kept` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.6 | 0 | 0 |
| adjudication.after_evidence | 1 | 0 | 0.6 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 4.4 | 0 | 0 |
| evidence_extraction | 5 | 0 | 4.5 | 0 | 0 |
| external_research.research | 4 | 0 | 2.2 | 0 | 0 |
| external_research.synthesis | 4 | 0 | 1.1 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.9 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
