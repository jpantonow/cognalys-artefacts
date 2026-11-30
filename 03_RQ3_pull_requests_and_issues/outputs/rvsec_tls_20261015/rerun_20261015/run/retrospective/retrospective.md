# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 3 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 67% |
| abstentions | 1 | 33% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `generation`
  - `generation:semantic:name_contradicts_behavior` — open `error_solutions/coordinated_drafts/com.zhangke.fread.debug_109000.apk/1_buildSSLFactory/semantic_validation.json`
    > buildSSLFactory still states 'ssl' but the patch removes it in favour of tls; rename it only under a rename_safety authorization, or add a correctly named function and switch the callers
- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.zhangke.fread.debug_109000.apk/2_buildSSLFactory_adjudication.json`
    > No source-level cause for the reported CrySL constraint violation is confirmed: buildSSLFactory contains an SSLv3 property assignment, but the supplied evidence does not establish that it binds to a t
  - `adjudication:the reported constraint cause cannot be established because the source does not resolve the defaultsslparameters.protoco` — open `error_solutions/v2_artifacts/com.zhangke.fread.debug_109000.apk/2_buildSSLFactory_adjudication.json`
    > Without the governed-event and argument binding, removing or replacing the source assignment would not be an evidence-supported repair for the reported CrySL constraint violation.
- **io.github.exclude0122.xivpn.debug_484.apk/<clinit>** ended at `generation`
  - `generation:semantic:user_setting_removed` — open `error_solutions/coordinated_drafts/io.github.exclude0122.xivpn.debug_484.apk/0__clinit_/semantic_validation.json`
    > the patch removes the behaviour behind the user setting "subscription_no_verify": a choice the user makes in the app's settings is the maintainer's design. Keep the setting and its branch working, and

## New failure signatures

- `adjudication:the reported constraint cause cannot be established because the source does not resolve the defaultsslparameters.protoco` — 1 run(s)
- `generation:semantic:name_contradicts_behavior` — 1 run(s)
- `generation:semantic:user_setting_removed` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 21 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 21 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 3 | 0.0 | 0 | 0 |
| adjudication.correction | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 7 | 0 | 3.6 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 2.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
