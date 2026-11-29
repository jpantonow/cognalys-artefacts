# Retrospective: r4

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

- **de.stephanlindauer.criticalmaps_104.apk/SHA1** ended at `adjudication`
  - `adjudication:policy_scope` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/0_SHA1_adjudication.json`
    > The policy expressly forbids changing a digest sent out of the process. The observed transmitted identifiers fail the policy's internal-only authorization conditions (SRC-003, SRC-004, SRC-012, SRC-01
  - `adjudication:external_identifier_contract` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/0_SHA1_adjudication.json`
    > The evidence does not establish whether a changed digest representation preserves backend and cross-release behavior. Any later migration must preserve the required identifier and device-token compari

## New failure signatures

- `adjudication:external_identifier_contract` — 1 run(s)
- `adjudication:policy_scope` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.7 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
