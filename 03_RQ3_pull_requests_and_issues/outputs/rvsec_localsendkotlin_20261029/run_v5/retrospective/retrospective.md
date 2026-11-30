# Retrospective: run_v5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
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

- **io.github.mouse233.localsendkotlin.debug_23.apk/loadOrCreateKeyStore** ended at `generation`
  - `generation:reported_finding_without_effect` — open `pull_requests/io.github.mouse233.localsendkotlin.debug_23.apk_loadOrCreateKeyStore_KeyPairSpec_pr.json`
    > the unit's patch resolved only loadOrCreateKeyStore [KeyStoreSpec] and its pull request is that finding's; this finding's code was left as the checker saw it

## New failure signatures

- `generation:reported_finding_without_effect` — 1 run(s)

## Stage history of findings run before

- io.github.mouse233.localsendkotlin.debug_23.apk/loadOrCreateKeyStore: validated → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 0.9 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.4 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.7 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
