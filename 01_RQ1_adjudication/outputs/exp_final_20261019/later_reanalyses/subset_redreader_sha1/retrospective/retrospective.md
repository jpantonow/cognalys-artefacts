# Retrospective: subset_redreader_sha1

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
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

- **org.quantumbadger.redreader_117.apk/sha1** ended at `generation`
  - `generation:incomplete` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/0_sha1/manifest.json`
    > patch_has_no_effect

## Recurring across runs

- `generation:incomplete` — 2 run(s)

## Reappeared after being absent

- `generation:incomplete` — 2 run(s)

## Stage history of findings run before

- org.quantumbadger.redreader_117.apk/sha1: generation → build → generation → validated → validated → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 4.3 | 0 | 0 |
| code_generation.coordinated_file | 11 | 0 | 16.9 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 2 | 0 | 2.1 | 0 | 0 |
| evidence_extraction | 4 | 2 | 1.1 | 0 | 0 |
| external_research.research | 4 | 2 | 1.1 | 0 | 0 |
| external_research.synthesis | 4 | 2 | 0.7 | 0 | 0 |
| patch_planning | 2 | 0 | 2.3 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
