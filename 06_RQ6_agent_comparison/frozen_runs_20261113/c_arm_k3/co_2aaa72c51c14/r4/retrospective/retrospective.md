# Retrospective: r4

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
  - `plan:replacing sha<n> with <id> in the one-argument helper.getfingerprint wrapper changes the fingerprint used for identity c` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > Replacing SHA1 with SHA-256 in the one-argument Helper.getFingerprint wrapper changes the fingerprint used for identity comparisons, but the expected fingerprints and their trusted replacements are no
  - `plan:a coordinated edit of expected fingerprints cannot be generated: their resource definitions and trustworthy certificate` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > A coordinated edit of expected fingerprints cannot be generated: their resource definitions and trustworthy certificate sources are not supplied, and no resource file is present in the exact-source ma
  - `plan:a display-consumer edit cannot be specified from the supplied contract and fragmentoptionsmisc.java is not in the exact-` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/0_getFingerprint_patch_plan.json`
    > A display-consumer edit cannot be specified from the supplied contract, and FragmentOptionsMisc.java is not in the exact-source manifest. Its compatibility requirements must be established rather than

## New failure signatures

- `plan:a coordinated edit of expected fingerprints cannot be generated: their resource definitions and trustworthy certificate` — 1 run(s)
- `plan:a display-consumer edit cannot be specified from the supplied contract and fragmentoptionsmisc.java is not in the exact-` — 1 run(s)
- `plan:replacing sha<n> with <id> in the one-argument helper.getfingerprint wrapper changes the fingerprint used for identity c` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.4 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 3.8 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 1.4 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
