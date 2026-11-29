# Retrospective: r4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **github.paroj.dsub2000_217.apk/md5Hex** ended at `plan`
  - `plan:replacing md<n> with <id> at md<n>hex changes both the transmitted token and persistent filenames which the current poli` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_patch_plan.json`
    > Replacing MD5 with SHA-256 at md5Hex changes both the transmitted token and persistent filenames, which the current policy expressly forbids; it would also leave the helper's name incorrect. [C1, C2, 
  - `plan:renaming the helper and updating its util and fileutil callers does not remove those policy prohibitions or preserve the` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_patch_plan.json`
    > Renaming the helper and updating its Util and FileUtil callers does not remove those policy prohibitions or preserve the established filename derivation. [C2, C3]
  - `plan:splitting callers while retaining md<n> for the existing token and filenames leaves the reported runtime violation. movi` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/0_md5Hex_patch_plan.json`
    > Splitting callers while retaining MD5 for the existing token and filenames leaves the reported runtime violation. Moving the same MD5 computation to another API or helper would conceal rather than res

## New failure signatures

- `plan:renaming the helper and updating its util and fileutil callers does not remove those policy prohibitions or preserve the` — 1 run(s)
- `plan:replacing md<n> with <id> at md<n>hex changes both the transmitted token and persistent filenames which the current poli` — 1 run(s)
- `plan:splitting callers while retaining md<n> for the existing token and filenames leaves the reported runtime violation. movi` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.8 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.4 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.5 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.7 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
