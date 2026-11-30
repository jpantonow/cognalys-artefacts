# Retrospective: subset_newpr

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 2 |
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

- **org.quantumbadger.redreader_117.apk/sha1** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/d2b58eae2982/production/logs/projects/186c0ff9de.log`
    > original_finding_source_predicate_still_present
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `build`
  - `build:production_failure_reproduces_on_base_commit` — open `application_results/build_validation/40d39da41dec/production/logs/projects/be04b4d231.log`
    > production_failure_reproduces_on_base_commit

## Recurring across runs

- `build:production_failure_reproduces_on_base_commit` — 9 run(s)
- `build:original_finding_source_predicate_still_present` — 6 run(s)

## Reappeared after being absent

- `build:original_finding_source_predicate_still_present` — 6 run(s)
- `build:production_failure_reproduces_on_base_commit` — 9 run(s)

## No longer seen when the same finding ran again

- org.quantumbadger.redreader_117.apk/sha1: `generation:semantic:stored_derived_value_changed` (last in run2; now ends at `build`)

## Stage history of findings run before

- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → adjudication → generation → generation → build
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: adjudication → build → build → crashed → build → build

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.6 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 2.1 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.2 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 1.4 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.4 | 0 | 0 |
| validation_fix.compiler_repair | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
