# Retrospective: run7

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 1 |
| generation_supported | 1 |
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

- **com.zfdang.zsmth_android.debug_1031.apk/getUnsafeOkHttpClient** ended at `validated`
- **com.zfdang.zsmth_android.debug_1031.apk/digest$okio** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.zfdang.zsmth_android.debug_1031.apk/1_digest_okio_adjudication.json`
    > No source-level cause for the reported order violation is confirmed. The analyzed bytecode shows one java.security.MessageDigest receiver obtained by getInstance, updated, and completed by digest, but
  - `adjudication:the reported order violation is not source-established: the visible receiver-linked call shape is get → update → digest` — open `error_solutions/v2_artifacts/com.zfdang.zsmth_android.debug_1031.apk/1_digest_okio_adjudication.json`
    > No source-level violation cause is confirmed from the supplied bytecode and rule evidence, so there is no established defect to repair.
  - `adjudication:repository source for digest$okio is absent from the packet` — open `error_solutions/v2_artifacts/com.zfdang.zsmth_android.debug_1031.apk/1_digest_okio_adjudication.json`
    > A source edit cannot be written or source-rechecked for the reported method because its file, imports, and contents were not supplied.
  - `adjudication:the packaged bytestring owner and version are unresolved between two candidate okio artifacts` — open `error_solutions/v2_artifacts/com.zfdang.zsmth_android.debug_1031.apk/1_digest_okio_adjudication.json`
    > There is no determined dependency declaration or artifact version to change, and no authoritative evidence that either candidate version is defective or fixed by a later version.

## Recurring across runs

- `adjudication:cause_unknown` — 29 run(s)
- `adjudication:the reported order violation is not source-established: the visible receiver-linked call shape is get → update → digest` — 7 run(s)
- `adjudication:the packaged bytestring owner and version are unresolved between two candidate okio artifacts` — 7 run(s)
- `adjudication:repository source for digest$okio is absent from the packet` — 7 run(s)

## Stage history of findings run before

- com.zfdang.zsmth_android.debug_1031.apk/getUnsafeOkHttpClient: validated → analysis → apply → generation → validated → validated
- com.zfdang.zsmth_android.debug_1031.apk/digest$okio: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.7 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.5 | 0 | 0 |
| detector_rule_proposal | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 3 | 2 | 0.5 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.5 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

## Verified knowledge recorded for later runs

- com.zfdang.zsmth_android.debug_1031.apk: import com.zfdang.zsmth_android.R

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
