# cognalys-artefacts

Data behind the paper *Cognalys: A Python Library Complementing RVSec with
Evidence-Guided Analysis and Repair* (undergraduate thesis, University of
Brasília, 2026). The library itself is at
[jpantonow/cognalys](https://github.com/jpantonow/cognalys).

[`PULL_REQUESTS.md`](PULL_REQUESTS.md) lists the 49 pull requests and 10 issues with their links,
states, origin (our earlier runs, the RVSec group's campaign, or our queues), and run folders.

## Layout

| Folder | Content |
|---|---|
| `paper/` | LaTeX source (`main.tex`, `referencias.bib`) and PDF of the paper, revised on November 29, 2026; it compiles with `latexmk -pdf main.tex`; the IEEEtran class and BibTeX style (LPPL, unmodified) are included |
| `00_method_and_sample/` | Case-study inventory and the runs behind the method section |
| `01_RQ1_adjudication/` | October 2026 snapshot: per-finding evidence, adjudications, plans, prompt traces; `outputs/exp_final_20261019/<run>/` holds the direct output of each of the 11 case-study runs (adjudications, plans, drafts, pull-request and issue previews, statistics) |
| `02_RQ2_build/` | Generated fixes, application at the branch tip, build reports and logs of the case-study runs |
| `03_RQ3_pull_requests_and_issues/` | Pull requests, issues, and maintainer responses collected on November 18, 2026, and `pr_states_20261123.csv`, the state of the 49 RVSec pull requests on November 23, 2026, the date the paper reports; `outputs/` holds the run folders (RVSec reports and Cognalys output) that produced 47 of the 49 pull requests, matched through `data/paper_data/prs_publicados_49.csv` (HTTP Shortcuts #576 has no finding identity, and Nextcloud Cookbook #204 comes from the case study in `01_RQ1_adjudication/`) |
| `04_RQ4_false_positives/` | False positives and violations without security impact |
| `05_RQ5_cost/` | Prompt traces of the 11 case-study runs and the cost computation |
| `06_RQ6_agent_comparison/` | Comparison units, agent runs, judged cards, the final answer key, judge readings (full and patch-only), tabulation scripts; `frozen_runs_20261113/` holds Cognalys's own run folders for every unit and replicate |
| `07_RQ7_dynamic_validation/` | RVSec reruns on original and patched APKs: build status, the RVSec reports of every repetition, labels |
| `08_discussion/` | Data cited in the discussion |
| `09_extra_non_rvsec_prs/` | Pull requests for non-RVSec findings (reported apart), with their states on November 18, 23, and 28, 2026 |
| `data/paper_data/` | Tables built for the paper (pull requests with origin, case-study findings) |
| `data/sample_inventory/` | Machine-readable case inventory and the script that rebuilds it |
| `preregistrations/` | Pre-registrations of the comparison and of the dynamic validation, with declared deviations and hashes |

Paths inside each folder mirror the original working tree (`outputs/...`,
`docs/...`), so scripts and records that reference those paths still resolve
relative to the folder.

## Notes

- The frozen configuration of the comparison refers to library revisions
  `fd90351` (80 runs) and `3dee64a` (four runs rerun after implementation
  defects were fixed) of the original development repository; the code
  published in `jpantonow/cognalys` is a later revision of the same library.
- All reported readings of the comparison use the final answer key.
  `judges/as_registered_20261116/` keeps the versions of the cards, answer key,
  and judge and tabulation scripts whose hashes the pre-registration records;
  they were later changed by the deviations it declares.
- APK binaries, cloned third-party repositories, credentials, and the RVSec
  group's raw campaign data are not included. Run folders keep the author's
  git identity and local working paths as recorded. The campaign is described in
  Costa, Miranda, and Bonifácio (manuscript submitted to ACM TOSEM).
- The paper reports pull-request states on November 23, 2026. The full collection
  is the one of November 18; between the two dates one pull request changed
  state (prim-ftpd #453, merged on November 22), and `pr_states_20261123.csv`
  gives each state with its merge and close times, read from the GitHub API.
  The maintainer-response records (`data/pr_outcomes/` inside the RQ folders)
  were refreshed on November 28, 2026. Times in the CSV files are UTC.
- BombusMod #316 is counted as incorporated although it was not merged on
  GitHub: the maintainer applied the change by hand (its `merged_at` is empty).
- Records that cite `artigo_tcc_latex/main.tex` refer to the paper, published
  here as `paper/main.tex`.
- Records are kept as produced (mostly English, some Portuguese).

## License

Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`.
Pull-request and issue texts written by third parties are public GitHub records
and remain under their authors' terms.
