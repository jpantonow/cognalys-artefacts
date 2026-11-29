# Retrospective: r1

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
  - `plan:changing helper.getfingerprint from sha<n> to <id> alone changes the returned value while leaving both existing comparis` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Changing Helper.getFingerprint from SHA1 to SHA-256 alone changes the returned value while leaving both existing comparisons incompatible. [C1, C2, C3, C4]
  - `plan:updating the comparisons in helper cannot be specified without the trusted certificates and both expected values and the` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Updating the comparisons in Helper cannot be specified without the trusted certificates and both expected values and their origins; substituting values or comparing a certificate with itself would not
  - `plan:updating r.string.fingerprint_fdroid requires its resource file which is not present in the exact-source manifest. c<n>` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Updating R.string.fingerprint_fdroid requires its resource file, which is not present in the exact-source manifest. [C4]

## New failure signatures

- `llm:call_failed:external_research.research` — 1 run(s)
- `plan:changing helper.getfingerprint from sha<n> to <id> alone changes the returned value while leaving both existing comparis` — 1 run(s)
- `plan:updating r.string.fingerprint_fdroid requires its resource file which is not present in the exact-source manifest. c<n>` — 1 run(s)
- `plan:updating the comparisons in helper cannot be specified without the trusted certificates and both expected values and the` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.6 | 0 | 0 |
| external_research | 2 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 2 | 0 | 0 | 0.2 | 0 | 1 |
| external_research.synthesis | 1 | 0 | 0 | 0.3 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.5 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
