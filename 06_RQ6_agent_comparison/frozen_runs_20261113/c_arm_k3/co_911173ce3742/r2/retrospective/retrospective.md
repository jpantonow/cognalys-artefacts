# Retrospective: r2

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
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `classify_no_change` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **github.paroj.dsub2000_217.apk/md5Hex** ended at `adjudication`
  - `adjudication:conditional_authorization_not_met` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > The policy authorizes only an internal, in-process discriminator and expressly forbids changing a digest sent out of process or used to name stored data. This helper does both.
  - `adjudication:migration_source_and_consumers_missing` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > The server validation implementation and complete image-path writer and reader inventory are not supplied. A coordinated migration preserving those consumers cannot be written from this packet.

## New failure signatures

- `adjudication:conditional_authorization_not_met` — 1 run(s)
- `adjudication:migration_source_and_consumers_missing` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.6 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
