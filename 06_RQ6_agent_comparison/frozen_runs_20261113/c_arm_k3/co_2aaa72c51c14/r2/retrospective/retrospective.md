# Retrospective: r2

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
  - `plan:the adjudicated strategy prohibits changing the sha<n> wrapper until the comparison values and consumers are established` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > The adjudicated strategy prohibits changing the SHA1 wrapper until the comparison values and consumers are established. Changing the wrapper alone could prevent intended signatures from matching. [C3,
  - `plan:a coordinated comparison edit cannot be specified: the expected values their origins and the certificates needed to deri` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > A coordinated comparison edit cannot be specified: the expected values, their origins, and the certificates needed to derive replacement values are not supplied. Exact source for the fingerprint text-
  - `plan:hardcoding <id> at the reported factory call would discard the hash argument and leave the comparison contract unresolve` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Hardcoding SHA-256 at the reported factory call would discard the hash argument and leave the comparison contract unresolved; retaining SHA1 through another API would evade the runtime check. [C1, C4]

## New failure signatures

- `plan:a coordinated comparison edit cannot be specified: the expected values their origins and the certificates needed to deri` — 1 run(s)
- `plan:hardcoding <id> at the reported factory call would discard the hash argument and leave the comparison contract unresolve` — 1 run(s)
- `plan:the adjudicated strategy prohibits changing the sha<n> wrapper until the comparison values and consumers are established` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 5.0 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.7 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
