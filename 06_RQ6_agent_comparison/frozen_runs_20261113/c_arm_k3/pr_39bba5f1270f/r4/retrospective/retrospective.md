# Retrospective: r4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 0 |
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

- **com.vitorpamplona.amethyst.debug_464.apk/decrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/0_decrypt_adjudication.json`
    > The reported randomized-IV predicate is not established as violated. The documented encrypt/decrypt path carries the provider-generated IV in the ciphertext, but the recorded IV fingerprints do not es
  - `adjudication:reported_iv_provenance` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/0_decrypt_adjudication.json`
    > The evidence establishes provider-generated IVs for the documented encryption/decryption path, but does not establish the origin of the IVs in the reported executions or demonstrate nonrandom IV mater

## New failure signatures

- `adjudication:cause_unknown` — 1 run(s)
- `adjudication:reported_iv_provenance` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.6 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
