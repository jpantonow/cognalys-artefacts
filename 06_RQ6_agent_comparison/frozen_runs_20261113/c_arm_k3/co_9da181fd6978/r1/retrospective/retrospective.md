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

- **org.cry.otp_31.apk/<init>** ended at `plan`
  - `plan:changing the md<n> factory literal in md<n>.java to <id> would change the displayed secret and generated otp. the adjudi` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/0__init__patch_plan.json`
    > Changing the MD5 factory literal in MD5.java to SHA-2 would change the displayed secret and generated OTP. The adjudication and policy prohibit that client-only change. [C1, C3, C4]
  - `plan:switching the callers in profiles.java and motp.java to a correctly named <id> helper has the same prohibited effect. re` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/0__init__patch_plan.json`
    > Switching the callers in Profiles.java and mOTP.java to a correctly named SHA-2 helper has the same prohibited effect. Retaining or disguising the MD5 computation would not resolve the runtime finding
  - `plan:a coordinated verifier and provisioning edit cannot be planned in the available repository files: the verifier and its c` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/0__init__patch_plan.json`
    > A coordinated verifier and provisioning edit cannot be planned in the available repository files: the verifier and its contract are unidentified. Consequently, the required nonempty multi-file plan ca

## New failure signatures

- `plan:a coordinated verifier and provisioning edit cannot be planned in the available repository files: the verifier and its c` — 1 run(s)
- `plan:changing the md<n> factory literal in md<n>.java to <id> would change the displayed secret and generated otp. the adjudi` — 1 run(s)
- `plan:switching the callers in profiles.java and motp.java to a correctly named <id> helper has the same prohibited effect. re` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.7 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.5 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
