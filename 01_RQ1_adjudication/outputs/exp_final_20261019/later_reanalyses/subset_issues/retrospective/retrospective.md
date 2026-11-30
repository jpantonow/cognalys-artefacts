# Retrospective: subset_issues

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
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

- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:a behavior-preserving secure replacement cannot be written from the supplied repository evidence: the current packaged k` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/0_fetch_adjudication.json`
    > A secure change requires new key/credential provisioning and coordinated encrypted-value handling; compiling and source-rechecking an arbitrary local replacement cannot establish that it supplies the 
- **github.paroj.dsub2000_217.apk/<init>** ended at `generation`
  - `generation:semantic:user_option_neutralized` — open `error_solutions/coordinated_drafts/github.paroj.dsub2000_217.apk/1__init_/semantic_validation.json`
    > the patch keeps an option's check but removes what the option turned on, so users who enabled it silently lose that behaviour: insecureSslSocketFactory is changed and is only used where the option is 

## New failure signatures

- `adjudication:a behavior-preserving secure replacement cannot be written from the supplied repository evidence: the current packaged k` — 1 run(s)

## Recurring across runs

- `generation:semantic:user_option_neutralized` — 2 run(s)

## Reappeared after being absent

- `generation:semantic:user_option_neutralized` — 2 run(s)

## No longer seen when the same finding ran again

- com.gelakinetic.mtgfam_99.apk/fetch: `generation:semantic:checked_exception_not_propagated` (last in subset_policy; now ends at `adjudication`)
- github.paroj.dsub2000_217.apk/<init>: `apply:original_code_absent_from_base_branch` (last in subset_gates; now ends at `generation`)

## Verdict changed since an earlier run

- com.gelakinetic.mtgfam_99.apk/fetch: proposed (`generation`, subset_policy) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- com.gelakinetic.mtgfam_99.apk/fetch: validated → crashed → adjudication → validated → generation → adjudication
- github.paroj.dsub2000_217.apk/<init>: validated → apply → crashed → validated → apply → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.8 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.5 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 2.0 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.3 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.1 | 0 | 0 |
| patch_planning | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
