# cognalys-artefacts

Data behind the paper *Cognalys: Evidence-Guided Analysis and Repair of Cryptographic API Misuse
Warnings* (undergraduate thesis, University of
Brasília, 2026). The library itself is at
[jpantonow/cognalys](https://github.com/jpantonow/cognalys).

[`PULL_REQUESTS.md`](PULL_REQUESTS.md) lists the 49 pull requests and 10 issues with their links,
states, origin (our earlier runs, the RVSec group's campaign, or our queues), and run folders.

## Layout

| Folder | Content |
|---|---|
| `paper/` | LaTeX source (`main.tex`, `referencias.bib`) and PDF of the paper, revised on November 30, 2026; it compiles with `latexmk -pdf main.tex`; the IEEEtran class and BibTeX style (LPPL, unmodified) are included |
| `00_method_and_sample/` | Case-study inventory and the runs behind the method section |
| `01_RQ1_adjudication/` | October 2026 snapshot: per-finding evidence, adjudications, plans, prompt traces; `outputs/exp_final_20261019/<run>/` holds the direct output of the 15 runs of the snapshot (11 with attributed calls in RQ5): adjudications, plans, drafts, pull-request and issue previews, statistics; `later_reanalyses/` holds reanalyses run after the snapshot (see its README) |
| `02_RQ2_build/` | Generated fixes, application at the branch tip, build reports and logs of the case-study runs |
| `03_RQ3_pull_requests_and_issues/` | Pull requests, issues, and maintainer responses collected on November 18, 2026, and `pr_states_20261123.csv`, the state of the 49 RVSec pull requests on November 23, 2026, the date the paper reports; `outputs/` holds the runs (RVSec report and Cognalys output) that opened 39 of the 49 pull requests; 6 more were opened from `01_RQ1_adjudication/outputs/exp_final_20261019/` (4 by snapshot runs, 2 by reanalyses in `later_reanalyses/`), and 4 opened on August 8–11 have no creation record (see `PULL_REQUESTS.md`) |
| `04_RQ4_false_positives/` | False positives and violations without security impact |
| `05_RQ5_cost/` | Prompt traces of the 15 runs of the snapshot (11 with attributed calls in RQ5) and the cost computation |
| `06_RQ6_agent_comparison/` | Comparison units, agent runs, judged cards, the final answer key, judge readings (full and patch-only), tabulation scripts; `frozen_runs_20261113/` holds Cognalys's own run folders for every unit and replicate; see its README for the names used, the units, how Table IV is built, and the material not reported |
| `07_RQ7_dynamic_validation/` | RVSec reruns on original and patched APKs, labels, and the script that prints Table V; see its README |
| `08_discussion/` | Data cited in the discussion |
| `09_extra_non_rvsec_prs/` | Pull requests for non-RVSec findings (reported apart), with their states on November 18, 23, and 28, 2026 |
| `data/paper_data/` | Tables built for the paper (pull requests with origin, case-study findings) |
| `data/sample_inventory/` | Case-study inventory of October 22, 2026 (APK and finding identities; superseded for pull-request counts) and the script that rebuilt it |
| `preregistrations/` | Every design and pre-registration of the comparison and of the dynamic validation, in time order, with what had already run when each was written (see its README) |

Paths inside each folder mirror the original working tree (`outputs/...`,
`docs/...`). Files needed by more than one research question are copied into
each folder, and the copies are byte-identical (canonical copies:
`data/paper_data/`, `data/sample_inventory/`, `preregistrations/`). Records
that cite those paths resolve relative to the folder. Scripts keep their
original relative paths: the library code they import is in
`00_method_and_sample/src` (set PYTHONPATH), and a script whose inputs are not
published says so in its folder's README (e.g., `montar_dados.py`).

## Run folder names

Run folders keep the names they had in the original working tree; nothing was
renamed. The naming changed as the work went on:

- `run_YYYYMMDD_HHMMSS` (August – October 2026): one Cognalys run, named by its
  start time. Most are our earlier runs (up to September 16) on RVSec reports
  that predate the campaign; the later ones ran on the campaign's data.
- `exp_final_20261019/` and `rerun_correcoes_20261022/`: the October case-study
  snapshot and its reruns (runs on the group's campaign data).
- Themed batches (October 15–17, 2026): before the automatic queue existed, each
  RVSec batch was named after the misuse it looked for (`tls`, `misuse`,
  `sslctx`) and holds one to four applications, listed in its `sources.csv`:

| Folder | Applications (APK) | Pull requests (run that opened them) |
|---|---|---|
| `rvsec_tls_20261015` | io.github.exclude0122.xivpn.debug, network.loki.messenger.fdroid.debug, com.zhangke.fread.debug (added later, run in `rerun_20261015/`) | 0xZhangKe/Fread #168 (`rerun_20261015/`), session-foundation/session-android #2241 (`session_20261015/`) |
| `rvsec_misuse_20261016` | org.jimvixx.smsecure.debug, com.seeker.seekprivacy.debug, top.yztz.msggo.debug, com.ritesh.cashiro.debug, livio.rssreader.debug (added later, in `rssreader/`) | javalc6/rssreader #4 (`rssreader/`), jimvixx/ShortMessageSecure #83 (`run/`), jimvixx/ShortMessageSecure #89 (`run_v3/`) |
| `rvsec_misuse3_20261016` | com.ounben.amaradio.debug, com.vrem.wifianalyzer.debug | ounben/AMARadio #122 (`run6/`) |
| `rvsec_misuse5_20261017` | com.idunnololz.summit.fdroid.debug, de.danoeh.antennapod.debug | idunnololz/summit #54 (`run/`) |
| `rvsec_sslctx_20261017` | com.zfdang.zsmth_android.debug | zfdang/zSMTH-Android #66 (`run8/`) |

- `rvsec_<app>_<date>` (from October 18): one queue folder per application,
  named with a short name of the app (e.g., `rvsec_notallyx_20261028`).
- `rvsec_<package>_<date>` (from November 1): when candidates came from the
  automatic queue, the folder took the Android package name with dots replaced
  by underscores (e.g., `rvsec_com_gigabytedevelopersinc_app_CometOTP_20261107`).

Inside a queue folder, the RVSec report sits at the root and only the Cognalys
run that opened the pull request is kept (`run/`, `run_v5/`, `run9/`, ...); earlier
attempts on the same report were left out. `PULL_REQUESTS.md` gives the run of each
pull request.

Other files of a queue folder: `sources.csv` (APK, repository, and commit of each application); `build.log` (F-Droid build); `rvsec_run.out` (RVSec exploration); `findings_all.jsonl` (every RVSec report of the app, when kept) and `findings_all.coverage.json` (methods the explorers reached); `findings.jsonl` (the reports in the app's own code, origin: app, the input of `cognalys run`); `findings_vN.jsonl` (the input of run_vN, when it differs); `runN.toml`, `runN.sh`, `runN.log` (configuration, command and log of each attempt, kept also for the attempts whose folder was left out); `driver.sh`, `pipeline.log` (the queue's driver). Within the kept run, `pull_requests/*_pr_created.json` records a published pull request and `issues/*_issue_created.json` a published issue. Logs and configurations named `run_ab*` and `run_valB*` belong to experiments and are not counted. The themed batch `rvsec_tls_20261015/` holds its runs in `rerun_20261015/` and `session_20261015/`.

## Notes

- The frozen configuration of the comparison refers to library revisions
  `fd90351` (80 runs) and `3dee64a` (four runs rerun after implementation
  defects were fixed) of the original development repository; the code
  published in `jpantonow/cognalys` is a later revision of the same library.
- All reported readings of the comparison use the final answer key,
  `judges/gabarito_v3.json` (its changes are listed in
  `judges/gabarito_v3_mudancas.md`). The two earlier versions it corrects are
  not published, so `build_gabarito_v3.py` cannot be rerun here.
  `judges/as_registered_20261116/` keeps the versions of the cards and of the
  judge and tabulation scripts whose hashes the pre-registration records; these
  files later changed as the pre-registration records.
- APK binaries, cloned third-party repositories, credentials, and the RVSec
  group's raw campaign data are not included. Run folders keep the author's
  git identity and local working paths as recorded. The campaign is described in
  Costa, Miranda, and Bonifácio (manuscript in preparation for journal submission).
- The paper reports pull-request states on November 23, 2026. The full collection
  is the one of November 18; between the two dates one pull request changed
  state (prim-ftpd #453, merged on November 22), and `pr_states_20261123.csv`
  gives each state with its merge and close times, read from the GitHub API.
  The maintainer-response records (`data/pr_outcomes/` inside the RQ folders)
  were refreshed on November 28, 2026. A maintainer response is a comment,
  review, close or merge by someone other than the author or a bot. Counted on
  the collection of November 18
  (`03_RQ3_pull_requests_and_issues/outputs/prs_reports/20261118_2258/collection.json`)
  by `03_RQ3_pull_requests_and_issues/scripts/count_responses.py`: 33 of the 49
  pull requests have one; the 16 without are all open on November 23. The
  pr_outcomes records of November 28 are not used for this count. Times in the CSV files are UTC.
- `impact_class` in `data/pr_outcomes/*.json` is the security impact that the adjudication of the run that produced the pull request recorded (field runtime_security_impact): security_impact = confirmed; no_security_impact = non_security (a rule-only violation); impact_not_established = the adjudication looked and could not establish an impact either way; not_recorded = no adjudication (a v1 analysis, a run whose artifacts are gone) or one that did not assess the impact. It is the pipeline's judgment at the time, not the maintainer's, and the same change can carry different classes in different runs (the SSL -> TLS pull requests: Session and zSMTH security_impact, Fread no_security_impact). No gate reads it.
- BombusMod #316 is counted as incorporated although it was not merged on
  GitHub: the maintainer applied the change by hand (its `merged_at` is empty).
- Records that cite `artigo_tcc_latex/main.tex` refer to the paper, published
  here as `paper/main.tex`.
- Records are kept as produced (mostly English, some Portuguese).

## License

Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`.
Pull-request and issue texts written by third parties are public GitHub records
and remain under their authors' terms.
