# Retrospective: subset_newpr2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 0 |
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

- **org.quantumbadger.redreader_117.apk/sha1** ended at `generation`
  - `generation:semantic:rename_references_not_updated` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/0_sha1/semantic_validation.json`
    > src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java
  - `generation:semantic:unnecessary_public_api_expansion` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/0_sha1/semantic_validation.json`
    > legacyDatabaseFilenameDigest
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `analysis`
  - `analysis:proposed_fix_requires_review` — open `error_solutions/evidence_reviews/rocks.poopjournal.metadataremover_20020.apk/1__clinit__evidence.json`

## New failure signatures

- `generation:semantic:rename_references_not_updated` — 1 run(s)

## Recurring across runs

- `analysis:proposed_fix_requires_review` — 5 run(s)
- `generation:semantic:unnecessary_public_api_expansion` — 2 run(s)

## Reappeared after being absent

- `analysis:proposed_fix_requires_review` — 5 run(s)
- `generation:semantic:unnecessary_public_api_expansion` — 2 run(s)

## No longer seen when the same finding ran again

- org.quantumbadger.redreader_117.apk/sha1: `build:original_finding_source_predicate_still_present` (last in subset_newpr; now ends at `generation`)
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: `build:production_failure_reproduces_on_base_commit` (last in subset_newpr; now ends at `analysis`)

## Stage history of findings run before

- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → generation → generation → build → generation
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: build → build → crashed → build → build → analysis

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.coordinated_file | 7 | 0 | 3.8 | 0 | 0 |
| evidence_extraction | 3 | 1 | 1.1 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 1.4 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
