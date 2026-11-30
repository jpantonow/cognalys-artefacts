# Retrospective: run_20260915_202333

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 5 |
| generation_supported | 4 |
| plan_valid | 4 |
| generated | 4 |
| build_passed | 2 |
| published | 1 |

## Where each finding stopped

- **name.gdr.acastus_photon_27.apk/handleIntent** ended at `apply`
  - `apply:invalid_coordinated_edit_count` — open `application_results/execution_report.json`
    > INVALID_COORDINATED_EDIT_COUNT
- **org.bombusmod_1422.apk/baosFromBase64** ended at `published`
- **org.nick.wwwjdic_2370.apk/<init>** ended at `validated`
- **org.tvheadend.tvhguide_21.apk/clearAll** ended at `build`
  - `build:no_gradle_settings_found` — open `.`
    > no_gradle_settings_found
- **ru.valle.btc_260.apk/<init>** ended at `adjudication`
  - `adjudication:missing implementation needed to determine safe remediation` — open `error_solutions/v2_artifacts/ru.valle.btc_260.apk/3__init__adjudication.json`
    > The packet does not contain the declaration, inheritance hierarchy, or `close()` implementation of `ru.valle.btc.BitcoinInputStream`. Consequently, a removal of the constructor's `bais.close()` call c

## New failure signatures

- `adjudication:missing implementation needed to determine safe remediation` — 1 run(s)
- `apply:invalid_coordinated_edit_count` — 1 run(s)

## Recurring across runs

- `build:no_gradle_settings_found` — 2 run(s)

## No longer seen when the same finding ran again

- name.gdr.acastus_photon_27.apk/handleIntent: `adjudication:cause_unknown` (last in run_20260915_175048; now ends at `apply`)
- name.gdr.acastus_photon_27.apk/handleIntent: `adjudication:unconfirmed reported predicate` (last in run_20260915_175048; now ends at `apply`)
- org.bombusmod_1422.apk/baosFromBase64: `adjudication:cause_unknown` (last in run_20260915_175048; now ends at `published`)
- org.bombusmod_1422.apk/baosFromBase64: `adjudication:deterministic_validation` (last in run_20260915_175048; now ends at `published`)
- org.nick.wwwjdic_2370.apk/<init>: `build:production_failure_reproduces_on_base_commit` (last in run_20260915_175048; now ends at `validated`)
- ru.valle.btc_260.apk/<init>: `adjudication:cause_unknown` (last in run_20260915_175048; now ends at `adjudication`)
- ru.valle.btc_260.apk/<init>: `adjudication:monitored_receiver_predicate_unestablished` (last in run_20260915_175048; now ends at `adjudication`)

## Progress of findings run before

- name.gdr.acastus_photon_27.apk/handleIntent: adjudication → apply
- org.bombusmod_1422.apk/baosFromBase64: adjudication → published
- org.nick.wwwjdic_2370.apk/<init>: build → validated
- org.tvheadend.tvhguide_21.apk/clearAll: build → build
- ru.valle.btc_260.apk/<init>: adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 0 | 5.1 | 0 | 0 |
| adjudication.correction | 2 | 0 | 1.1 | 0 | 0 |
| code_generation.coordinated_file | 5 | 0 | 2.1 | 0 | 0 |
| code_generation.single_method | 2 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 5 | 0 | 3.3 | 0 | 0 |
| external_research.research | 5 | 0 | 5.0 | 0 | 0 |
| external_research.synthesis | 5 | 0 | 2.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.1 | 0 | 0 |
| patch_planning | 4 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.7 | 0 | 0 |
| spec_generation.external_research | 1 | 0 | 1.4 | 0 | 0 |
| spec_generation.synthesis | 1 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
