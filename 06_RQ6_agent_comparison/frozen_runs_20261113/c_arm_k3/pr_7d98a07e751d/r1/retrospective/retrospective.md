# Retrospective: r1

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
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

- **io.github.thatsfguy.meshcore.native.debug_1.apk/seal** ended at `generation`
  - `generation:reported_finding_without_effect` — open `pull_requests/io.github.thatsfguy.meshcore.native.debug_1.apk_seal_CipherSpec_pr.json`
    > the unit's patch resolved only getOrCreateKey [KeyGeneratorSpec] and its pull request is that finding's; this finding's code was left as the checker saw it

## New failure signatures

- `generation:reported_finding_without_effect` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 1.1 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 0 | 1.4 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 0 | 3.4 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 2.1 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.5 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0 | 0.2 | 0 | 0 |

## Verified knowledge recorded for later runs

- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.After
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Assert.assertArrayEquals
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Assert.assertEquals
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Assert.assertNotNull
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Assert.assertTrue
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Before
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.Test
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.junit.runner.RunWith
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.robolectric.RobolectricTestRunner
- io.github.thatsfguy.meshcore.native.debug_1.apk: import org.robolectric.annotation.Config

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
