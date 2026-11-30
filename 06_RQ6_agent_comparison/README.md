# RQ6: comparison with coding agents

Comparison units, agent and Cognalys runs (`outputs/comparison_20261113/runs/<unit>/<arm>_r<replica>`,
`frozen_runs_20261113/`), cards, judge readings (`outputs/comparison_20261113/judges/`), and the
tabulation scripts behind Table IV of the paper. Arms reported in the paper: C (Cognalys), T, S, O
(first block), TP and SP2 (second block).

## Not reported

These files are kept for completeness; no number in the paper uses them.

| Material | Where | Why it is not reported |
|---|---|---|
| OP arm (Codex CLI with `gpt-6.1-sol`, given the process), 25 runs | `outputs/comparison_20261113/runs/*/OP_r*` | dropped on November 17, before any of its runs was judged, when the subscription quota ran out |
| SP arm (first version of SP2), 9 runs | `outputs/comparison_20261113/runs/*/SP_r*` | the model's safeguards stopped its prompt; replaced by SP2 |
| D arm (Cognalys with Claude Sonnet), 17 of 40 runs | `00_method_and_sample/outputs/comparison_20261113/cognalys_d_arm_k3` | partial, not compared |
| Readings with the second version of the answer key | `00_method_and_sample/outputs/comparison_20261113/judges/phase2_v2_k3` | the answer key was corrected; only the final version is used |
| Design of November 11 (28 units, paired test, human calibration) | `00_method_and_sample/docs/especificacoes/ESPEC_COMPARACAO.md` | reduced to 20 units with descriptive counts to limit cost |
