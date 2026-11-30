# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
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

- **io.github.thatsfguy.meshcore.native.debug_1.apk/seal** ended at `validated`
- **io.github.thatsfguy.meshcore.native.debug_1.apk/unseal** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.github.thatsfguy.meshcore.native.debug_1.apk/2_unseal_adjudication.json`
    > No violation cause is established. The detector did not observe an IV producer; the source shows a provider-generated IV for intact vault-produced blobs, but the reported inputs are not tied to that p
  - `adjudication:reported_iv_provenance` — open `error_solutions/v2_artifacts/io.github.thatsfguy.meshcore.native.debug_1.apk/2_unseal_adjudication.json`
    > The source establishes provider-generated IV provenance for intact vault outputs, but not the origin of the IVs in the reported executions. The missing producer observation alone does not establish th

## New failure signatures

- `adjudication:reported_iv_provenance` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 25 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 25 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.3 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.7 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 4 | 0 | 3.4 | 0 | 0 |
| external_research.research | 4 | 2 | 0.7 | 0 | 0 |
| external_research.synthesis | 4 | 2 | 0.5 | 0 | 0 |
| patch_planning | 1 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
