# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 4 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 20% |
| abstentions | 4 | 80% |
| published | 0 | 0% |

Actions taken: `abstain` 4, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.ounben.amaradio.debug_159.apk/platformTrustManager** ended at `adjudication`
  - `adjudication:no authoritative dependency remediation target` — open `error_solutions/v2_artifacts/com.ounben.amaradio.debug_159.apk/0_platformTrustManager_adjudication.json`
    > The packet identifies a direct okhttp 5.5.0 graph node, but supplies no authoritative affected/fixed-version range, replacement, or upstream fix for the observed lifecycle. A dependency version change
- **com.ounben.amaradio.debug_159.apk/newSslSocketFactory** ended at `adjudication`
  - `adjudication:no source edit should be generated: the observed documented null-argument initialization matches the rule's own known fa` — open `error_solutions/v2_artifacts/com.ounben.amaradio.debug_159.apk/1_newSslSocketFactory_adjudication.json`
    > The bytecode supplies null KeyManager[] and SecureRandom arguments to SSLContext.init, while the governing API permits null manager arrays and the verified CrySL rule explicitly records documented pro
- **com.ounben.amaradio.debug_159.apk/md5** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.ounben.amaradio.debug_159.apk/2_md5_evidence.json`
    > The resolved java.security.MessageDigest.getInstance call receives the compile-time literal "MD5", which violates the MessageDigest specification's SHA-256/SHA-384/SHA-512 algorithm constraint.
- **com.vrem.wifianalyzer.debug_72.apk/calculateChildType** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.vrem.wifianalyzer.debug_72.apk/3_calculateChildType_adjudication.json`
    > No source-level cause for the reported order violation is established: the reviewed receiver performs update(byte[]) before digest(), satisfying the verified update-then-digest branch (CLM-005). Separ
  - `adjudication:the reported order defect cannot be repaired because no source-level order cause is established: <id> confirms the model` — open `error_solutions/v2_artifacts/com.vrem.wifianalyzer.debug_72.apk/3_calculateChildType_adjudication.json`
    > Do not generate an order-sequence edit. The confirmed MD5 constraint violation is a distinct rule requirement and requires a separately scoped finding or authorization for any behavior-preserving migr
- **com.vrem.wifianalyzer.debug_72.apk/calculateGraphType** ended at `validated`

## New failure signatures

- `adjudication:no authoritative dependency remediation target` — 1 run(s)
- `adjudication:no source edit should be generated: the observed documented null-argument initialization matches the rule's own known fa` — 1 run(s)
- `adjudication:the reported order defect cannot be repaired because no source-level order cause is established: <id> confirms the model` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 8 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 8 run(s)

## No longer seen when the same finding ran again

- com.ounben.amaradio.debug_159.apk/platformTrustManager: `adjudication:cause_unknown` (last in rerun2; now ends at `adjudication`)
- com.ounben.amaradio.debug_159.apk/platformTrustManager: `adjudication:the artifact and resolved version that contributed okhttp<n>.internal.platform.platform to the apk are not established` (last in rerun2; now ends at `adjudication`)
- com.ounben.amaradio.debug_159.apk/platformTrustManager: `adjudication:the reported method's source is absent only bytecode is supplied` (last in rerun2; now ends at `adjudication`)
- com.ounben.amaradio.debug_159.apk/platformTrustManager: `adjudication:the runtime algorithm used by trustmanagerfactory.getdefaultalgorithm is unestablished so failure of the rule's <path> a` (last in rerun2; now ends at `adjudication`)
- com.ounben.amaradio.debug_159.apk/newSslSocketFactory: `adjudication:documented_rule_false_positive_no_safe_edit` (last in rerun2; now ends at `adjudication`)
- com.ounben.amaradio.debug_159.apk/newSslSocketFactory: `adjudication:unsupported_dependency_remediation` (last in rerun2; now ends at `adjudication`)

## Stage history of findings run before

- com.ounben.amaradio.debug_159.apk/platformTrustManager: adjudication → adjudication → adjudication
- com.ounben.amaradio.debug_159.apk/newSslSocketFactory: adjudication → adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 0 | 4.5 | 0 | 0 |
| adjudication.correction | 4 | 0 | 3.1 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 0.9 | 0 | 0 |
| evidence_extraction | 6 | 0 | 4.8 | 0 | 0 |
| external_research.research | 5 | 2 | 3.7 | 0 | 0 |
| external_research.synthesis | 5 | 2 | 1.6 | 0 | 0 |
| issue_presentation | 2 | 0 | 0.3 | 0 | 0 |
| patch_planning | 2 | 0 | 1.6 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
