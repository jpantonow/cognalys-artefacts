# Retrospective: r1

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
  - `adjudication:server_migration_target` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > The configured server implementation and token contract are not identified well enough to write a coordinated compatible change; a client-only SHA-256 substitution is not established as safe.
  - `adjudication:persisted_image_paths` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > Existing digest-named image files must remain accessible after an update; changing the shared helper changes their lookup paths.
  - `adjudication:case_policy_scope` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_adjudication.json`
    > The supplied policy excludes transmitted digests and digests naming stored data. A change affecting these uses needs separate authorization and a compatible migration strategy.

## New failure signatures

- `adjudication:case_policy_scope` — 1 run(s)
- `adjudication:persisted_image_paths` — 1 run(s)
- `adjudication:server_migration_target` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.4 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
