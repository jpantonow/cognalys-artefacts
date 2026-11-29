# Retrospective: r2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **br.eng.thsouza.winterhold.debug_8.apk/derive** ended at `generation`
  - `generation:semantic:runtime_discriminator_still_uses_digest` — open `error_solutions/coordinated_drafts/br.eng.thsouza.winterhold.debug_8.apk/0_derive/semantic_validation.json`
    > replace the digest-derived discriminator with explicit variant/capability logic

## New failure signatures

- `generation:semantic:runtime_discriminator_still_uses_digest` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.8 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0 | 0.3 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.8 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| issue_text_rewrite | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
