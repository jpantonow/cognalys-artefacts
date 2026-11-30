# Retrospective: rerun2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 2 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 1 |

## Coverage

Denominator: 3 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 33% |
| abstentions | 2 | 67% |
| published | 1 | 33% |

Actions taken: `abstain` 2, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **livio.rssreader.debug_120.apk/platformTrustManager** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/0_platformTrustManager_adjudication.json`
    > No source-level cause of the reported algorithm constraint is confirmed. The method passes the runtime result of TrustManagerFactory.getDefaultAlgorithm() to getInstance(String), and that result is no
  - `adjudication:the runtime algorithm used by trustmanagerfactory.getdefaultalgorithm is unestablished so failure of the rule's <path> a` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/0_platformTrustManager_adjudication.json`
    > No source-level cause for the reported constraint is established: the bytecode shows a runtime-selected default algorithm, not its value.
  - `adjudication:the reported method's source is absent only bytecode is supplied` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/0_platformTrustManager_adjudication.json`
    > A source edit to the reported library method cannot be written from the packet.
  - `adjudication:the artifact and resolved version that contributed okhttp<n>.internal.platform.platform to the apk are not established` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/0_platformTrustManager_adjudication.json`
    > The direct declaration is okhttp:5.4.0, but the supplied evidence does not conclusively attribute the APK class to that resolved artifact; no dependency upgrade target is safe.
- **livio.rssreader.debug_120.apk/newSslSocketFactory** ended at `adjudication`
  - `adjudication:documented_rule_false_positive_no_safe_edit` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/1_newSslSocketFactory_adjudication.json`
    > The confirmed init(null, TrustManager[]{parameter}, null) invocation is a documented SSLContextSpec false-positive shape for API-valid null arguments relying on provider defaults. The rule rejects the
  - `adjudication:unsupported_dependency_remediation` — open `error_solutions/v2_artifacts/livio.rssreader.debug_120.apk/1_newSslSocketFactory_adjudication.json`
    > No authoritative advisory, project release note, or fix commit establishes that the owning OkHttp version is defective or names a fixed version. Publishing an upgrade would require a maintainer-approv
- **livio.rssreader.debug_120.apk/writeFile** ended at `published`

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:unsupported_dependency_remediation` — 2 run(s)
- `adjudication:the reported method's source is absent only bytecode is supplied` — 2 run(s)
- `adjudication:the runtime algorithm used by trustmanagerfactory.getdefaultalgorithm is unestablished so failure of the rule's <path> a` — 2 run(s)
- `adjudication:documented_rule_false_positive_no_safe_edit` — 2 run(s)
- `adjudication:the artifact and resolved version that contributed okhttp<n>.internal.platform.platform to the apk are not established` — 2 run(s)

## Reappeared after being absent

- `adjudication:documented_rule_false_positive_no_safe_edit` — 2 run(s)
- `adjudication:the artifact and resolved version that contributed okhttp<n>.internal.platform.platform to the apk are not established` — 2 run(s)
- `adjudication:the reported method's source is absent only bytecode is supplied` — 2 run(s)
- `adjudication:the runtime algorithm used by trustmanagerfactory.getdefaultalgorithm is unestablished so failure of the rule's <path> a` — 2 run(s)
- `adjudication:unsupported_dependency_remediation` — 2 run(s)

## Stage history of findings run before

- livio.rssreader.debug_120.apk/platformTrustManager: adjudication → adjudication
- livio.rssreader.debug_120.apk/newSslSocketFactory: adjudication → adjudication
- livio.rssreader.debug_120.apk/writeFile: validated → published

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 2 | 0.9 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 4 | 3 | 1.1 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 1 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.5 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
