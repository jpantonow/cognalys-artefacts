# Retrospective: r2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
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

- **org.cry.otp_31.apk/hmac_sha** ended at `generation`
  - `generation:semantic:reported_value_untouched` — open `error_solutions/coordinated_drafts/org.cry.otp_31.apk/0_hmac_sha/semantic_validation.json`
    > the reported call at TOTP.java:47 is unchanged and still receives the reported value HmacSHA1, so the finding is not fixed. Change the value or where it comes from, or decide that no safe fix exists a

## New failure signatures

- `generation:semantic:reported_value_untouched` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1 | 0.8 | 0 | 0 |
| adjudication.correction | 2 | 0 | 1 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 0 | 2.4 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1 | 0.9 | 0 | 0 |
| external_research | 2 | 0 | 1 | 0.0 | 0 | 0 |
| external_research.research | 2 | 0 | 1 | 0.5 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 1 | 0.5 | 0 | 0 |
| patch_planning | 2 | 0 | 0 | 0.8 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
