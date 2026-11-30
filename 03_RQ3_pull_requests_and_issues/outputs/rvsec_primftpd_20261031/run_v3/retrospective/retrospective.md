# Retrospective: run_v3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 50% |
| abstentions | 1 | 50% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.primftpd.debug_71.apk/init** ended at `plan`
  - `plan:no supported edit can be specified under the supplied constraints. the requested validation requires planned edits and n` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > No supported edit can be specified under the supplied constraints. The requested validation requires planned edits and no generation blockers, but inventing such edits would repeat the rejected unsafe
  - `plan:basecipher.init: changing desede to aes at secretkeyspec mismatches the negotiated cipher and key rejecting desede chang` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > BaseCipher.init: changing DESede to AES at SecretKeySpec mismatches the negotiated cipher and key; rejecting DESede changes unauthorized legacy compatibility. Another DESede key API does not coordinat
  - `plan:basecipher.init: changing <path> locally changes the wire cipher without coordinating negotiation and the peer. the resp` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > BaseCipher.init: changing AES/CBC/NoPadding locally changes the wire cipher without coordinating negotiation and the peer. The responsible factories and negotiation paths are unidentified; candidate S
- **org.primftpd.debug_71.apk/init** ended at `validated`

## New failure signatures

- `plan:basecipher.init: changing <path> locally changes the wire cipher without coordinating negotiation and the peer. the resp` — 1 run(s)
- `plan:basecipher.init: changing desede to aes at secretkeyspec mismatches the negotiated cipher and key rejecting desede chang` — 1 run(s)
- `plan:no supported edit can be specified under the supplied constraints. the requested validation requires planned edits and n` — 1 run(s)

## No longer seen when the same finding ran again

- org.primftpd.debug_71.apk/init: `plan:basecipher.init transformation: replacing <path> locally would change the negotiated wire cipher without a corresponding` (last in run_v2; now ends at `plan`)
- org.primftpd.debug_71.apk/init: `plan:basecipher.init: substituting aes for desede at secretkeyspec would mismatch the negotiated cipher and key rejecting des` (last in run_v2; now ends at `plan`)
- org.primftpd.debug_71.apk/init: `plan:cipher selection and negotiation: a coordinated replacement for desede and aes-cbc cannot be specified from the supplied` (last in run_v2; now ends at `plan`)

## Stage history of findings run before

- org.primftpd.debug_71.apk/init: plan → plan
- org.primftpd.debug_71.apk/init: validated → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.8 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |
| patch_planning.call_site_sources | 1 | 0 | 0.7 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.5 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
