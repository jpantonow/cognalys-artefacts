# Retrospective: subset_revisao_lacunas

## Funnel

| Stage | Findings |
|---|---|
| analysed | 8 |
| cause_confirmed | 8 |
| generation_supported | 8 |
| plan_valid | 8 |
| generated | 6 |
| build_passed | 5 |
| published | 0 |

## Coverage

Denominator: 8 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 7 | 88% |
| abstentions | 1 | 12% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 7

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `validated`
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `generation`
  - `generation:semantic:shipped_ciphertext_removed` — open `error_solutions/coordinated_drafts/com.gelakinetic.mtgfam_99.apk/1_fetch/semantic_validation.json`
    > the code decrypts data written into the application with a constant key; the patch removes both the key and that data, so the app no longer has what the feature needs and it stops working. Removing th
- **com.vrem.wifianalyzer_71.apk/calculateGraphType** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.vrem.wifianalyzer_71.apk/2_calculateGraphType_evidence.json`
    > GraphWrapper.calculateGraphType calls java.security.MessageDigest.getInstance with the literal "MD5", which is outside the MessageDigestSpec factory-algorithm allow-list of SHA-256, SHA-384, and SHA-5
- **eu.faircode.email_2322.apk/getFingerprint** ended at `build`
  - `build:production_failure_reproduces_on_base_commit` — open `application_results/build_validation/2aaa72c51c14/production/logs/projects/7c08daf555.log`
    > production_failure_reproduces_on_base_commit
- **github.paroj.dsub2000_217.apk/<init>** ended at `validated`
- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `validated`
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `validated`
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `validated`

## New failure signatures

- `generation:semantic:shipped_ciphertext_removed` — 1 run(s)

## Recurring across runs

- `adjudication:no_safe_fix` — 11 run(s)
- `build:production_failure_reproduces_on_base_commit` — 10 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 11 run(s)
- `build:production_failure_reproduces_on_base_commit` — 10 run(s)

## No longer seen when the same finding ran again

- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the patch must preserve decryption of existing ciphertext and any service persisted-record or protocol format that suppl` (last in run2; now ends at `validated`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the required compatible change target is unresolved: the packet identifies decryption of base<n> ciphertext with the fix` (last in run2; now ends at `validated`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:a behavior-preserving secure replacement cannot be written from the supplied repository evidence: the current packaged k` (last in subset_issues; now ends at `generation`)
- com.vrem.wifianalyzer_71.apk/calculateGraphType: `adjudication:comparison_constant_provenance_missing` (last in run2; now ends at `adjudication`)
- eu.faircode.email_2322.apk/getFingerprint: `adjudication:the digest-derived certificate fingerprint may have an external persisted cross-release protocol identity or security co` (last in run2; now ends at `build`)
- eu.faircode.email_2322.apk/getFingerprint: `adjudication:the sha<n>-producing source expression and the resolved <path> of the reviewed two-argument method are not established` (last in run2; now ends at `build`)
- github.paroj.dsub2000_217.apk/<init>: `generation:semantic:user_option_neutralized` (last in subset_issues; now ends at `validated`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:cause_unknown` (last in run2; now ends at `validated`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:the supplied source and rendered report establish an unproven crysl predicate but do not establish whether the actual ke` (last in run2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the configuration record compatibility contract is unresolved. a remediation must preserve the ability to decrypt existi` (last in run2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the packet does not contain the configuration ciphertext producer or format definition needed to write a correct decrypt` (last in run2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:cause_unknown` (last in run2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:changing the current b<n> bytes risks breaking compatibility with configuration records that are processed using the exi` (last in run2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:required-provenance predicate and diagnostic attribution are unresolved: the rule names <path> but supplies neither thei` (last in run2; now ends at `validated`)

## Verdict changed since an earlier run

- com.gelakinetic.mtgfam_99.apk/fetch: abstained (`adjudication`, run2) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- com.gelakinetic.mtgfam_99.apk/fetch: abstained (`adjudication`, subset_issues) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.
- eu.faircode.email_2322.apk/getFingerprint: abstained (`adjudication`, run2) → proposed (`build`); the model was given identical evidence, so the flip is model variance.
- org.fedorahosted.freeotp_48.apk/encrypt: abstained (`adjudication`, run2) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- org.quantumbadger.redreader_117.apk/parseConfig: abstained (`adjudication`, run2) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- org.quantumbadger.redreader_117.apk/parseConfig: abstained (`adjudication`, run2) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication → adjudication → adjudication → validated
- com.gelakinetic.mtgfam_99.apk/fetch: validated → adjudication → validated → generation → adjudication → generation
- com.vrem.wifianalyzer_71.apk/calculateGraphType: adjudication → apply → validated → adjudication → adjudication
- eu.faircode.email_2322.apk/getFingerprint: adjudication → build → build → adjudication → adjudication → build
- github.paroj.dsub2000_217.apk/<init>: validated → apply → validated → apply → generation → validated
- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → adjudication → adjudication → adjudication → validated
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → adjudication → adjudication → validated
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → adjudication → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 8 | 1 | 6.0 | 0 | 0 |
| adjudication.correction | 3 | 0 | 1.0 | 0 | 0 |
| code_generation.coordinated_file | 25 | 0 | 14.3 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 4 | 0 | 2.9 | 0 | 0 |
| evidence_extraction | 9 | 1 | 6.1 | 0 | 0 |
| external_research.research | 16 | 16 | 0.0 | 0 | 0 |
| external_research.synthesis | 16 | 16 | 0.0 | 0 | 0 |
| patch_planning | 8 | 0 | 3.3 | 0 | 0 |
| patch_planning.correction | 5 | 0 | 4.1 | 0 | 0 |
| pr_generation.maintainer_summary | 6 | 0 | 0.9 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.6 | 0 | 0 |
| validation_fix.compiler_repair | 3 | 0 | 0.6 | 0 | 0 |

## Verified knowledge recorded for later runs

- org.quantumbadger.redreader_117.apk: import org.junit.Assert.assertEquals
- org.quantumbadger.redreader_117.apk: import org.junit.Assert.assertFalse
- org.quantumbadger.redreader_117.apk: import org.junit.Assert.assertTrue
- org.quantumbadger.redreader_117.apk: import org.junit.Assert.assertArrayEquals

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
