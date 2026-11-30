# Retrospective: run_v2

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
  - `plan:basecipher.init: substituting aes for desede at secretkeyspec would mismatch the negotiated cipher and key rejecting des` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > BaseCipher.init: substituting AES for DESede at SecretKeySpec would mismatch the negotiated cipher and key; rejecting DESede would break legacy paths whose removal is not authorized. Replacing SecretK
  - `plan:cipher selection and negotiation: a coordinated replacement for desede and aes-cbc cannot be specified from the supplied` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > Cipher selection and negotiation: a coordinated replacement for DESede and AES-CBC cannot be specified from the supplied files. The responsible factories and paths are unidentified, and candidate nego
  - `plan:basecipher.init transformation: replacing <path> locally would change the negotiated wire cipher without a corresponding` — open `error_solutions/v2_artifacts/org.primftpd.debug_71.apk/0_init_patch_plan.json`
    > BaseCipher.init transformation: replacing AES/CBC/NoPadding locally would change the negotiated wire cipher without a corresponding peer change. A coordinated replacement is subject to the unidentifie
- **org.primftpd.debug_71.apk/init** ended at `validated`

## New failure signatures

- `plan:basecipher.init transformation: replacing <path> locally would change the negotiated wire cipher without a corresponding` — 1 run(s)
- `plan:basecipher.init: substituting aes for desede at secretkeyspec would mismatch the negotiated cipher and key rejecting des` — 1 run(s)
- `plan:cipher selection and negotiation: a coordinated replacement for desede and aes-cbc cannot be specified from the supplied` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 2.6 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.7 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 6.5 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 4 | 0 | 3.5 | 0 | 0 |
| external_research.research | 4 | 0 | 2.7 | 0 | 0 |
| external_research.synthesis | 4 | 0 | 2.0 | 0 | 0 |
| patch_planning | 2 | 0 | 1.1 | 0 | 0 |
| patch_planning.call_site_sources | 1 | 0 | 1.2 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.9 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
