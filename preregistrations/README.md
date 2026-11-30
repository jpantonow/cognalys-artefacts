# Designs and pre-registrations

Every design and pre-registration of the agent comparison (RQ6) and of the dynamic validation (RQ7), in time
order, with what had already run or been seen when each was written. Times are local (-03:00). The dated
records keep the words they were written with ("Desvio"); later changes are listed here as corrections of
errors or as additions after the registration.

| When | Document | What it fixed | Already run or seen |
|---|---|---|---|
| Oct. 23 | `PLANO_VALIDACAO_DINAMICA.md` | plan of the dynamic validation (RVSec on the patched APK) | nothing of the validation |
| Nov. 10 | `plano_fable_20261110_20261112_trecho.md` (excerpt of the work plan), section "2026-11-10 (noite)" | the user's decisions before the design, among them that time is not a criterion | no comparison run |
| Nov. 11, 04:01 | `ESPEC_COMPARACAO.md` (commit 9afc560) | design of the comparison: 28 units, paired test, the author's blind scoring of 40 cards | no comparison run |
| Nov. 12, 13:26 | `plano_fable_20261110_20261112_trecho.md`, section "2026-11-12 (tarde)" (commit 955da7e) | the delivery date; the comparison reduced to a descriptive one of about 15 units | no comparison run |
| Nov. 13, 00:40 | `06_RQ6_agent_comparison/outputs/comparison_20261113/sample.json` | the 20 units, drawn with seed 20261113 | no run |
| Nov. 14, 17:45 | `preregistro_rejulgamento_20261114.md` | rerun of C (k3) and rejudgment of every card; the readings and blindness probes | first block (S, O, T) run and judged once; C's rerun started, no run finished |
| Nov. 14, 17:58 (revised 19:00) | `preregistro_bracos_mais_20261114.md` | arms TP and SP: the process prompt | no TP or SP run |
| Nov. 15, 08:36 and 10:40 | `DESVIO_SP_20261115.md` | SP stopped by the model's safeguards; SP2 with a reworded prompt | 9 SP runs |
| Nov. 15, 14:20 (clarified 15:00) | `preregistro_validacao_prs_20261115.md` | dynamic validation of every published pull request: population, procedure, labels | the six pilot cases; no build or RVSec run of a new case (the clarifications followed two builds) |
| Nov. 16 | `DESVIO_C_FALHAS_20261116.md` | C's 4 failed runs (pipeline defects) replaced by the same units rerun at revision 3dee64a | C's 80 runs |
| Nov. 16 | `preregistro_gabarito_v3_20261116.md` | answer key v3 (a correction of errors in v2) and its rejudgment; the rule for fixes already at the tip, set that night after the v3 results | v2 readings |
| Nov. 16 | `preregistro_opcao_a_20261116.md` | second block: the port to the branch tip, SP2 replicas 3-4, the tabulation rule; the port and SP2's last two replicas were added after TP's runs and SP2's first two replicas had been scored (the merge preview showed TP 24 of 38 and SP2 16 of 23) | TP, SP2 r1-r2 and C scored with v3 |
| Nov. 17 | `preregistro_opcao_a_20261116.md`, later sections | blindness probe of the second block (sample and prompt fixed at 18:54, before any second-block result was printed); S, T and O kept in the paper; OP dropped at 15:37 after 25 of 80 runs (20 of r1, 5 of r2), before any of its runs was judged; SP2 r3-r4 judged in a session of their own | second-block runs; at 18:57 a test of the tabulation printed TP and SP2 r1-r2 |
| Nov. 17-18 | `preregistro_validacao_prs_20261115.md`, later sections | label corrections (labels the registered rule assigned wrongly): the governed call removed by the patch, the reported message gone while older messages remain, and the review of every label other than *corrected* on Nov. 18. Additions after the registration: the original report's explorers for FreeOTP, the seven pull requests with old-format messages, and the six excluded pull requests with values fixed from recorded sources (`pr_cases_desvio6.json`) | the validation's first results |

The first block has no hashed pre-registration; "pre-registered" in the paper applies to the second block and
to the dynamic validation. Its design of November 11 and why it was reduced are listed under "Not reported" in
`06_RQ6_agent_comparison/README.md`.

For the check that no unit's own maintainer response reached C's runs, see the section "Leakage check" of
`06_RQ6_agent_comparison/README.md`.
