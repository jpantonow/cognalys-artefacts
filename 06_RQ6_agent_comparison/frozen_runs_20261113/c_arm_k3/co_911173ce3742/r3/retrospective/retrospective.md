# Retrospective: r3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 0 |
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

- **github.paroj.dsub2000_217.apk/md5Hex** ended at `adjudication`
  - `adjudication:policy_exclusion` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > The supplied policy authorizes only in-process recomputed discriminators and expressly prohibits changing digests used for stored-file keys or sent out of process. Both exclusions apply here.

## New failure signatures

- `adjudication:policy_exclusion` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.3 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.1 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
