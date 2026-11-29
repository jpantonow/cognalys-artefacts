# Retrospective: r1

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

Actions taken: `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.philkes.notallyx.debug_71134.apk/md5Hash** ended at `build`
  - `build:gradle_return_code_<n>` — open `application_results/build_validation/fff072cb8953/patched_tests/logs/projects/8bd5154cd2.log`
    > gradle_return_code_1

## New failure signatures

- `build:gradle_return_code_<n>` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0 | 0.3 | 0 | 0 |
| code_generation.coordinated_file | 4 | 0 | 0 | 1.8 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.5 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0 | 0.5 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
