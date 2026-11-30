# Retrospective: run3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 25% |
| abstentions | 3 | 75% |
| published | 0 | 0% |

Actions taken: `abstain` 3, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **me.ash.reader.debug_47.apk/platformTrustManager** ended at `adjudication`
  - `adjudication:no authoritative dependency remediation is supplied` — open `error_solutions/v2_artifacts/me.ash.reader.debug_47.apk/0_platformTrustManager_adjudication.json`
    > No supplied advisory, project changelog, or upstream fix commit establishes that the candidate OkHttp version is defective for this behavior and that a later version corrects it. A dependency upgrade 
  - `adjudication:owning artifact and upgrade target are unresolved` — open `error_solutions/v2_artifacts/me.ash.reader.debug_47.apk/0_platformTrustManager_adjudication.json`
    > The repository directly declares a candidate OkHttp coordinate, but the evidence does not establish that it is the resolved artifact and version that supplied okhttp3.internal.platform.Platform in the
- **me.ash.reader.debug_47.apk/newSslSocketFactory** ended at `adjudication`
  - `adjudication:documented_false_positive_no_corrective_edit` — open `error_solutions/v2_artifacts/me.ash.reader.debug_47.apk/1_newSslSocketFactory_adjudication.json`
    > The reported missing generatedKeyManagers predicate is the rule's documented false-positive shape for API-permitted null manager initialization that uses provider defaults. Replacing the null value so
  - `adjudication:unsupported_dependency_remediation` — open `error_solutions/v2_artifacts/me.ash.reader.debug_47.apk/1_newSslSocketFactory_adjudication.json`
    > No dependency update can be written safely: the exact resolved artifact that supplied okhttp3.internal.platform.Platform is unestablished, and the packet contains no authoritative affected/fixed-versi
- **me.ash.reader.debug_47.apk/digest$okio** ended at `adjudication`
  - `adjudication:unresolved_dependency_owner_and_edit_target` — open `error_solutions/v2_artifacts/me.ash.reader.debug_47.apk/2_digest_okio_adjudication.json`
    > The finding is in packaged third-party ByteString code, but the supplied dependency evidence cannot determine whether okio:3.7.0 or okio-jvm:3.7.0 supplied that class. No repository source target or u
- **me.ash.reader.debug_47.apk/setupSsl** ended at `validated`

## New failure signatures

- `adjudication:documented_false_positive_no_corrective_edit` — 1 run(s)

## Recurring across runs

- `adjudication:unsupported_dependency_remediation` — 3 run(s)
- `adjudication:owning artifact and upgrade target are unresolved` — 3 run(s)
- `adjudication:unresolved_dependency_owner_and_edit_target` — 3 run(s)
- `adjudication:no authoritative dependency remediation is supplied` — 3 run(s)

## Reappeared after being absent

- `adjudication:unsupported_dependency_remediation` — 3 run(s)

## No longer seen when the same finding ran again

- me.ash.reader.debug_47.apk/newSslSocketFactory: `adjudication:a dependency remediation target is unresolved: the declared okhttp coordinate is only a likely carrier of the apk class` (last in run2; now ends at `adjudication`)
- me.ash.reader.debug_47.apk/newSslSocketFactory: `adjudication:no source-backed edit can be generated because the reported okhttp<n>.internal.platform.platform method is present only` (last in run2; now ends at `adjudication`)

## Stage history of findings run before

- me.ash.reader.debug_47.apk/platformTrustManager: adjudication → adjudication → adjudication → adjudication → adjudication
- me.ash.reader.debug_47.apk/newSslSocketFactory: adjudication → adjudication → adjudication → adjudication → adjudication
- me.ash.reader.debug_47.apk/digest$okio: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- me.ash.reader.debug_47.apk/setupSsl: validated → validated → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 2 | 1.6 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.2 | 0 | 0 |
| detector_rule_proposal | 1 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 7 | 4 | 3.3 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| issue_presentation | 3 | 2 | 0.1 | 0 | 0 |
| patch_planning | 1 | 0 | 0.7 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
