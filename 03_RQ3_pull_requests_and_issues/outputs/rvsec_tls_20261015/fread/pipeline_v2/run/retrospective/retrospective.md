# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 1 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 2 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `adjudication`
  - `adjudication:a maintainer must decide whether satisfying the rule's exact <path> selector whitelist is allowed to sacrifice negotiati` — open `error_solutions/v2_artifacts/com.zhangke.fread.debug_109000.apk/0_buildSSLFactory_adjudication.json`
    > No source-level edit can both satisfy the rule's exact SSLContext selector predicate and preserve negotiation across TLSv1.2 and TLSv1.3. A reviewer must choose the intended compatibility policy befor
- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.zhangke.fread.debug_109000.apk/1_buildSSLFactory_adjudication.json`
    > No source-level cause for the reported CrySL constraint violation is confirmed: buildSSLFactory contains an SSLv3 property assignment, but the supplied evidence does not establish that it binds to a t
  - `adjudication:the reported constraint cause cannot be established because the source does not resolve the defaultsslparameters.protoco` — open `error_solutions/v2_artifacts/com.zhangke.fread.debug_109000.apk/1_buildSSLFactory_adjudication.json`
    > Without the governed-event and argument binding, removing or replacing the source assignment would not be an evidence-supported repair for the reported CrySL constraint violation.

## New failure signatures

- `adjudication:a maintainer must decide whether satisfying the rule's exact <path> selector whitelist is allowed to sacrifice negotiati` — 1 run(s)
- `adjudication:the reported constraint cause cannot be established because the source does not resolve the defaultsslparameters.protoco` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 21 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 21 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 2.5 | 0 | 0 |
| adjudication.correction | 2 | 0 | 1.3 | 0 | 0 |
| evidence_extraction | 3 | 3 | 0.0 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
