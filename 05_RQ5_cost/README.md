# RQ5: cost

## Case study (October 2026 snapshot)

Every number of RQ5 for the 34 case-study findings comes from
`outputs/exp_final_20261019/consolidated/rq5_cost.json`, key `values`, window 1 (runs that started up to
2026-10-20 13:49:30, the start of `subset_bitbanana_scope6`):

| Key | Value | Meaning |
|---|---:|---|
| `N` | 11 | runs in window 1 (`runs_window1`) |
| `CALLS` | 569 | model calls attributed to the 34 findings |
| `TOTAL` | 35.71 | US$, all 34 findings |
| `MED` | 0.77 | US$, median per finding |
| `ISS` | 17.98 | US$, the 16 issue proposals |
| `BITBANANA` | 10.43 | US$, the two BitBanana findings |

The figures are list prices (`data/llm_prices.json`) of the counted calls: every call was served on the
standard tier and cached input is priced at the full input rate, so they bound the price of those calls from
above; they are not the total spent.

The 11 generated fixes (findings with `solution: true` in `outputs/exp_final_20261019/consolidated/findings.json`)
are summed from `per_finding_window1`: PR pronto (7) 11.005 + correção não aplicável (3) 1.723 + correção gerada,
sem PR (1) 0.459 = US$ 13.19 (13.187), i.e., 37% of 35.71. The group "PR (committed draft, build success)" in
`groups_window1` covers only the first seven.

`scripts/rq5_cost_snapshot.py` rebuilds `rq5_cost.json` from the prompt traces under `outputs/exp_final_20261019/`;
it imports the library, so set `PYTHONPATH=00_method_and_sample/src` and point the library at this folder's prices with
`COGNALYS_LLM_PRICES=05_RQ5_cost/data/llm_prices.json` (run from the repository root). The traces of all 15 runs of the
snapshot are here; four of them (`subset_bitbanana_scope3` to `scope6`) have no call attributed by finding name, and the
script records only `scope6`, the run that closes window 1. Run this way, it reproduces every window-1 key of
`rq5_cost.json` (`values` N to BITBANANA, `groups_window1`, `per_finding_window1`, `runs_window1`, the left-out calls). The
window-2 and earlier keys (`K`, `ALL`, `FREEOTP`, `CALLS_window2`, `runs_window2_extra`, `before_window2`) also read the
traces of later and earlier runs that are not in this folder (later reanalyses are in
`01_RQ1_adjudication/outputs/exp_final_20261019/later_reanalyses/`), so a rerun here gives other values for them.

## Comparison (RQ6 cost per run)

`outputs/comparison_20261113/cost_k3.json` (written by `cost_k3.py`) gives the cost per run of each arm of the
comparison; C's figure is US$ 0.10 per run as billed on the Flex tier (batch pricing) and 0.19 at list price.
It is a per-run figure: one uncached pass over a unit of one or two findings, whereas the snapshot
median sums every rerun of a finding. `outputs/comparison_20261113/judges/tabela_final_k3.md` is a copy of the
table in `06_RQ6_agent_comparison` (see the note at its top).
