# Retrospective: r3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **eu.faircode.email_2322.apk/getFingerprint** ended at `plan`
  - `plan:candidate: replace the sha<n> default with <id> in helper.getfingerprint. the expected comparison values and full compar` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Candidate: replace the SHA1 default with SHA-256 in Helper.getFingerprint. The expected comparison values and full comparison logic are not supplied, so this edit alone cannot preserve the signer-iden
  - `plan:candidate: migrate the expected fingerprints and comparison code alongside the helper. trusted <id> values or their sour` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Candidate: migrate the expected fingerprints and comparison code alongside the helper. Trusted SHA-256 values or their source certificates are not supplied, and the referenced resource and FragmentOpt
  - `plan:candidate: keep sha<n> for the comparisons while changing the default. passing sha<n> to the same governed digest factor` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Candidate: keep SHA1 for the comparisons while changing the default. Passing SHA1 to the same governed digest factory still triggers the runtime rule; reproducing it through an unobserved API would ev

## New failure signatures

- `plan:candidate: keep sha<n> for the comparisons while changing the default. passing sha<n> to the same governed digest factor` — 1 run(s)
- `plan:candidate: migrate the expected fingerprints and comparison code alongside the helper. trusted <id> values or their sour` — 1 run(s)
- `plan:candidate: replace the sha<n> default with <id> in helper.getfingerprint. the expected comparison values and full compar` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.3 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
