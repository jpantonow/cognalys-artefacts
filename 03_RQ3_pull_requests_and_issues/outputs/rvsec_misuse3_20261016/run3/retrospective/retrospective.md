# Retrospective: run3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 5 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 40% |
| abstentions | 3 | 60% |
| published | 0 | 0% |

Actions taken: `abstain` 3, `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.ounben.amaradio.debug_159.apk/platformTrustManager** ended at `adjudication`
  - `adjudication:no authoritative dependency remediation target` — open `error_solutions/v2_artifacts/com.ounben.amaradio.debug_159.apk/0_platformTrustManager_adjudication.json`
    > The packet identifies a direct okhttp 5.5.0 graph node, but supplies no authoritative affected/fixed-version range, replacement, or upstream fix for the observed lifecycle. A dependency version change
- **com.ounben.amaradio.debug_159.apk/newSslSocketFactory** ended at `adjudication`
  - `adjudication:no source edit should be generated: the observed documented null-argument initialization matches the rule's own known fa` — open `error_solutions/v2_artifacts/com.ounben.amaradio.debug_159.apk/1_newSslSocketFactory_adjudication.json`
    > The bytecode supplies null KeyManager[] and SecureRandom arguments to SSLContext.init, while the governing API permits null manager arrays and the verified CrySL rule explicitly records documented pro
- **com.ounben.amaradio.debug_159.apk/md5** ended at `validated`
- **com.vrem.wifianalyzer.debug_72.apk/calculateChildType** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.vrem.wifianalyzer.debug_72.apk/3_calculateChildType_evidence.json`
    > The reported order violation is confirmed because MessageDigest.getInstance("MD5") does not satisfy the rule's constrained Get event; therefore the later update(byte[]) and digest() calls are not prec
- **com.vrem.wifianalyzer.debug_72.apk/calculateGraphType** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/com.vrem.wifianalyzer.debug_72.apk/4_calculateGraphType/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/kotlin/com/vrem/wifianalyzer/wifi/graphutils/GraphWrapper.kt:185
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/com.vrem.wifianalyzer.debug_72.apk/4_calculateGraphType/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/kotlin/com/vrem/wifianalyzer/wifi/graphutils/GraphWrapper.kt:185

## Recurring across runs

- `adjudication:no_safe_fix` — 10 run(s)
- `adjudication:no authoritative dependency remediation target` — 3 run(s)
- `adjudication:no source edit should be generated: the observed documented null-argument initialization matches the rule's own known fa` — 3 run(s)
- `generation:semantic:stored_derived_value_changed` — 2 run(s)

## No longer seen when the same finding ran again

- com.ounben.amaradio.debug_159.apk/md5: `analysis:proposed_fix_requires_review` (last in run2; now ends at `validated`)
- com.vrem.wifianalyzer.debug_72.apk/calculateGraphType: `generation:semantic:runtime_discriminator_still_uses_digest` (last in run2; now ends at `generation`)

## Verdict changed since an earlier run

- com.ounben.amaradio.debug_159.apk/md5: abstained (`adjudication`, run) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- com.ounben.amaradio.debug_159.apk/platformTrustManager: adjudication → adjudication → adjudication → adjudication → adjudication
- com.ounben.amaradio.debug_159.apk/newSslSocketFactory: adjudication → adjudication → adjudication → adjudication → adjudication
- com.ounben.amaradio.debug_159.apk/md5: adjudication → analysis → validated
- com.vrem.wifianalyzer.debug_72.apk/calculateChildType: adjudication → adjudication → adjudication
- com.vrem.wifianalyzer.debug_72.apk/calculateGraphType: validated → generation → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 5 | 0.0 | 0 | 0 |
| adjudication.correction | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 13 | 0 | 7.9 | 0 | 0 |
| evidence_extraction | 6 | 6 | 0.0 | 0 | 0 |
| external_research.research | 5 | 5 | 0.0 | 0 | 0 |
| external_research.synthesis | 5 | 5 | 0.0 | 0 | 0 |
| issue_presentation | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 2.0 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.2 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
