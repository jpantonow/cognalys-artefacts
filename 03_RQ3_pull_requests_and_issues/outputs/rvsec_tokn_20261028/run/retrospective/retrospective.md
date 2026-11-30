# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 1 |
| build_passed | 1 |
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

- **me.diamondforge.tokn.debug_22.apk/encrypt** ended at `generation`
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/me.diamondforge.tokn.debug_22.apk/0_encrypt/semantic_validation.json`
    > the key material still comes from GCM_TAG_LENGTH, the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as public as befor
- **me.diamondforge.tokn.debug_22.apk/decrypt** ended at `validated`

## New failure signatures

- `generation:semantic:constant_key_material_kept` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 1 | 1.3 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 3.7 | 0 | 0 |
| code_generation.coordinated_file | 14 | 0 | 6.4 | 0 | 0 |
| evidence_extraction | 6 | 2 | 4.2 | 0 | 0 |
| external_research.research | 6 | 4 | 1.1 | 0 | 0 |
| external_research.synthesis | 6 | 4 | 0.4 | 0 | 0 |
| patch_planning | 3 | 0 | 1.1 | 0 | 0 |
| patch_planning.correction | 3 | 0 | 3.6 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
