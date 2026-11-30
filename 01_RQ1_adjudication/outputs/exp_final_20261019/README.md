# October 2026 case-study snapshot (34 findings)

`consolidated/findings.json` holds the 34 case-study findings together (Table II of
the paper). Each record gives the final outcome of the finding (`outcome`) and the
run whose analysis produced it (`run`): `run2` 28, `subset_gates` 2, and
`subset_policy`, `subset_policy2`, `subset_bitbanana` and
`subset_bitbanana_scope6` 1 each. It was written on October 20, 2026, at 14:27
by `consolidate_results.py`, which combines `run2` with the targeted reruns that
followed it and keeps the latest analysis of each finding. `consolidated/README.md`
(in Portuguese) describes the consolidation.

## The 15 runs of the snapshot

The folders at the root of this directory are the 15 runs of the snapshot, from
October 19, 00:53 to October 20, 14:01:

| Run | Role |
|---|---|
| `run`, `subset_openai` | first runs of October 19, superseded by `run2` (not combined) |
| `run2` | the full run over the 34 findings |
| `subset_gates`, `subset_policy`, `subset_policy2` | targeted reruns |
| `subset_bitbanana`, `subset_bitbanana_readers`, `subset_bitbanana_readers2`, `subset_bitbanana_scope`, `subset_bitbanana_scope2` ... `subset_bitbanana_scope6` | targeted reruns of the BitBanana findings |

`consolidate_results.py` combines the 13 runs from `run2` to
`subset_bitbanana_scope6`. It also needs each run's `error_methods/<apk>.apk/`
folders, which these copies do not hold (the `*.apk` exclusion applied when the
folders were copied also removed those directories), so it does not run from
this folder as published.

Cost (RQ5): all 15 runs started in the RQ5 window; the cost script
(`05_RQ5_cost/scripts/rq5_cost_snapshot.py`) records 12, and 11 have calls
attributed by finding name (569 calls, US$35.71). The unattributed calls would
raise the total to at most 577 calls and US$36.80, with the same US$0.77 median.
The prompt traces the script reads are in `05_RQ5_cost/outputs/exp_final_20261019/`.

## later_reanalyses/

Reanalyses of some of the 34 findings run after the snapshot was assembled
(October 20, 15:33, to November 12). They are not part of the case study and do
not change `consolidated/findings.json`, but they opened pull requests and issues:
FreeOTP #521 (`subset_revisao_lacunas`), FreeOTP #524
(`subset_revisao_lacunas_v7`), mtg-familiar #669 and DSub2000 #177
(`subset_issues`). See `PULL_REQUESTS.md` at the repository root.
