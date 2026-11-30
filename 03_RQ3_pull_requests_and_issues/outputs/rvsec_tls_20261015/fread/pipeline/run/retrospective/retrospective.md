# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `generation`
  - `generation:semantic:name_contradicts_behavior` — open `error_solutions/coordinated_drafts/com.zhangke.fread.debug_109000.apk/0_buildSSLFactory/semantic_validation.json`
    > buildSSLFactory still states 'ssl' but the patch removes it in favour of tls; rename it only under a rename_safety authorization, or add a correctly named function and switch the callers
- **com.zhangke.fread.debug_109000.apk/buildSSLFactory** ended at `validated`

## New failure signatures

- `generation:semantic:name_contradicts_behavior` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.6 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 11 | 0 | 4.0 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 2 | 0 | 1.2 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.6 | 0 | 0 |
| external_research.research | 2 | 0 | 3.3 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 2.3 | 0 | 0 |
| patch_planning | 2 | 0 | 1.4 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.4 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |
| spec_generation.external_research | 1 | 0 | 1.9 | 0 | 0 |
| spec_generation.synthesis | 1 | 0 | 0.5 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
