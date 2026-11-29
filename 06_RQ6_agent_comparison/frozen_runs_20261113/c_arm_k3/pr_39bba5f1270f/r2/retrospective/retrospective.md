# Retrospective: r2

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
    > No violation of randomized[src] is confirmed. Decrypt copies the IV from its input; the class's own encryption path prefixes a provider-generated IV, but the observed decrypt inputs are not linked to 
  - `adjudication:observed_iv_provenance` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/0_decrypt_adjudication.json`
    > The reported IVs are copied from decrypt inputs, but the evidence does not establish whether those inputs were produced by the provider-IV encryption path or otherwise had randomized IVs. A violation 

## New failure signatures

- `adjudication:cause_unknown` — 1 run(s)
- `adjudication:observed_iv_provenance` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.9 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
