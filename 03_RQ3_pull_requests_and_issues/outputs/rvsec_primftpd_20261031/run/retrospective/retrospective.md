# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 4 |
| plan_valid | 4 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 4 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 4

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.primftpd.debug_71.apk/fingerprint** ended at `generation`
  - `generation:semantic:protocol_mandated_algorithm` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/0_fingerprint/semantic_validation.json`
    > the code implements a certificate or key fingerprint, and the patch stops using MD5 there: a fingerprint is compared with values computed elsewhere (a published fingerprint, a pinned value, one shown 
  - `generation:semantic:value_still_configures_other_api` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/0_fingerprint/semantic_validation.json`
    > the patch gives fingerprint "SHA-1" instead of "MD5", but super is still given "MD5" (sshd-core-0.14.0/src/org/apache/sshd/common/digest/MD5.java). Both sides are configured by the same value, so chan
- **org.primftpd.debug_71.apk/init** ended at `generation`
  - `generation:semantic:reported_value_untouched` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/1_init/semantic_validation.json`
    > the reported call at BaseCipher.java:60 is unchanged and still receives the reported value DESede, so the finding is not fixed. Change the value or where it comes from, or decide that no safe fix exis
- **org.primftpd.debug_71.apk/init** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/4_init/semantic_validation.json`
- **org.primftpd.debug_71.apk/loadKeys** ended at `generation`
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/6_loadKeys/semantic_validation.json`
    > IoUtils declares no static copy(...)
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/org.primftpd.debug_71.apk/6_loadKeys/semantic_validation.json`
    > Base64 declares no static getEncoder(...)

## New failure signatures

- `generation:semantic:reported_value_untouched` — 1 run(s)
- `generation:semantic:value_still_configures_other_api` — 1 run(s)

## Recurring across runs

- `generation:semantic:symbol_not_declared_in_repository` — 6 run(s)
- `generation:semantic:unintended_behavior_change` — 4 run(s)
- `llm:call_failed:external_research.research` — 3 run(s)
- `generation:semantic:protocol_mandated_algorithm` — 3 run(s)

## Reappeared after being absent

- `generation:semantic:protocol_mandated_algorithm` — 3 run(s)
- `generation:semantic:symbol_not_declared_in_repository` — 6 run(s)
- `generation:semantic:unintended_behavior_change` — 4 run(s)
- `llm:call_failed:external_research.research` — 3 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 6 | 1 | 8.8 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.behavior_review | 3 | 0 | 2.2 | 0 | 0 |
| code_generation.coordinated_file | 21 | 0 | 14.5 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.9 | 0 | 0 |
| evidence_extraction | 12 | 2 | 9.7 | 0 | 0 |
| external_research.research | 12 | 5 | 14.6 | 0 | 1 |
| external_research.synthesis | 11 | 5 | 9.4 | 0 | 0 |
| patch_planning | 6 | 0 | 4.7 | 0 | 0 |
| patch_planning.correction | 5 | 0 | 11.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
