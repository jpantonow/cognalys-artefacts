# Retrospective: run_v3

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

- **me.diamondforge.tokn.debug_22.apk/encrypt** ended at `validated`
- **me.diamondforge.tokn.debug_22.apk/decrypt** ended at `generation`
  - `generation:incomplete` — open `error_solutions/coordinated_drafts/me.diamondforge.tokn.debug_22.apk/2_decrypt/manifest.json`
    > patch_has_no_effect

## Recurring across runs

- `generation:incomplete` — 2 run(s)

## Stage history of findings run before

- me.diamondforge.tokn.debug_22.apk/decrypt: generation → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 5 | 0 | 4.2 | 0 | 0 |
| code_generation.coordinated_file | 8 | 0 | 5.0 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.6 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 3.1 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
