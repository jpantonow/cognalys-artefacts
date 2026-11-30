# RQ7: dynamic validation

RVSec was rerun on the original and the patched APK of each pull request (same commit, same Gradle task; the
patched APK has the pull request's diff applied unchanged). Table V of the paper is printed by

```
python3 07_RQ7_dynamic_validation/scripts/table_v.py
```

run from the repository root. It reads `outputs/dynamic_validation_20261114/results_prs.json` and the states
of November 23 in `03_RQ3_pull_requests_and_issues/pr_states_20261123.csv`, and prints:

| | Corr. | Not corr. | Tests | Not verif. | Incon. | Not run | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Incorporated | 15 | 2 | 1 | 3 | 0 | 1 | 22 |
| Closed | 8 | 2 | 0 | 0 | 0 | 0 | 10 |
| Open | 10 | 0 | 0 | 3 | 1 | 3 | 17 |
| Total | 33 | 4 | 1 | 6 | 1 | 4 | 49 |

## Files

All under `outputs/dynamic_validation_20261114/`:

- `results_prs.json` and `results_prs.md`: one entry per pull request (49), with its case, specification,
  repetitions, the cells of every run (base and patched) and its label; `results_prs.md` is the same in a table.
- `results.json` and `results.md`: the six cases of the first validation (November 14), before it was extended
  to the published pull requests.
- `pr_cases.json`, `pr_cases_resolved.json`, `pr_cases_oldmsg.json`, `pr_cases_desvio6.json`: the cases, the
  values fixed for each (commit, Gradle task, APK, site), and the cases added later with the source of each
  value.
- `build_status.json`, `build_status_prs.json`: build result of each original and patched APK.
- `runs/`, `runs_origin_tools/`, `runs_version/`: the RVSec reports of every repetition (Monkey and APE; the
  explorers of the original report for FreeOTP; the campaign's RVSec image for a few cases).
- `patches/`: the diffs applied to build the patched APKs.
- `classify.py`, `classify_prs.py`, `classify_origin_tools.py`: the labelling code.
- `queue_prs*.sh`, `chain_*.sh`, `tools/`: the build and run scripts.
- `pr_correspondence.md`, `diff_classes_20261117.*`: checks that each validated diff is the published one, and
  the kind of change in each diff.
- `../../docs/`: the plan of October 23 and the pre-registration of November 15 (canonical copy in
  `preregistrations/`).

## Fields

- `status` is the label of Table V.
- `pr_status` is the state on November 18, with prim-ftpd #453 still open; the states on November 23 are in
  `03_RQ3_pull_requests_and_issues/pr_states_20261123.csv`, which is what `scripts/table_v.py` uses.

## From labels to Table V columns

| Column | Labels in `status` | n |
|---|---|---:|
| Corr. | corrigido 21; já validado (14/11, 3 repetições) 4; corrigido (chamada removida pelo patch) 2; corrigido (mensagem reportada sumiu; restam outras já presentes no original) 5; corrigido (o patch desliga o caminho que executava o site) 1 | 33 = 21 + 4 + 2 + 5 + 1 |
| Not corr. | não corrigido 3; não corrigido (a violação reportada passou para outro método do mesmo arquivo) 1 | 4 |
| Tests | sem mudança de produção (o PR só altera testes) | 1 |
| Not verif. | não verificável (a violação reportada não aparece em nenhum dos dois APKs; …) 4; não verificável (o original executou o site sem violação; …) 2 | 6 |
| Incon. | inconclusivo (cobertura) | 1 |
| Not run | excluído 3; não compilou 1 (MetadataRemover #264) | 4 |

Verifiable cases are the corrected, not corrected and test-only ones: 33 + 4 + 1 = 38.

## Label definitions

The paper defines each label in its subsection "Dynamic Validation of Published Pull Requests" (paragraphs
"Review of labels" and "Additions after the registration").
`results_prs.md` repeats the definitions at its top. The label corrections of November 17-18 are corrections
of labels the registered rule assigned wrongly (for example, *inconclusive* for a patch that removed the
governed call); the dated record of each is in the pre-registration.

## What "corrected" means

A pull request is corrected when, on the patched APK, the reported violation no longer appeared in the patched
method, or when the patch removed the governed call or turned off, by default, the path to it. It says
nothing about the rest of the application: other messages of the same specification, already present on the
original APK and untouched by the patch, can remain at the same method.
