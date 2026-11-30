# RQ6: comparison with coding agents

Comparison units, agent and Cognalys runs (`outputs/comparison_20261113/runs/<unit>/<arm>_r<replica>`,
`frozen_runs_20261113/`), cards, judge readings (`outputs/comparison_20261113/judges/`), and the
tabulation scripts behind Table IV of the paper. Arms reported in the paper: C (Cognalys), T, S, O
(first block), TP and SP2 (second block).

## Names

Letters: T = Terra, S = Sonnet, O = Sol; P = given the process.

| Arm in the paper | What it is | Folders |
|---|---|---|
| S, O, T (first block) | Claude Code with `claude-sonnet-5-5`, Codex CLI with `gpt-6.1-sol`, Codex CLI with `gpt-6.1-terra`; given the finding and the repository | `outputs/comparison_20261113/runs/<unit>/S_rK`, `O_rK`, `T_rK` |
| TP, SP2 (second block) | T and S given Cognalys's process as instructions; SP2 is the second version of SP | `outputs/comparison_20261113/runs/<unit>/TP_rK`, `SP2_rK`; the port to the branch tip in `outputs/comparison_20261113/port_phase/` |
| C | Cognalys at library revision `fd90351` | `frozen_runs_20261113/c_arm_k3/`; `outputs/comparison_20261113/cognalys_arm_k3_swapped/` lists the runs used, with its 4 failed runs replaced by `frozen_runs_20261113/c_arm_k3_fixes/` (revision `3dee64a`) |

Other arms: see Not reported. In `judges/cards_k3/key.json`, `class_publish` is a run's outcome counting only what
the pipeline would publish and `class_all` its outcome counting every generated patch, including one the
pipeline would hold (the paper counts `class_all` for C).

## Units

The 20 units were drawn on November 13, 2026 by `outputs/comparison_20261113/build_sample.py` with seed
20261113 (`outputs/comparison_20261113/sample.json`):

- 10 `pr_<id>` units from the population of published pull requests, one per finding, stratified by state:
  incorporated 3, open 5, closed 2; `<id>` is the finding id the population recorded for the pull request.
- 10 `co_<id>` units from the 28-unit cohort of the design of November 11, stratified as no pull request 9 and
  our pull request closed 1; `<id>` is the first 12 hex digits of the SHA-256 of the unit's unique error ids,
  sorted and joined by "|".

| Unit | Stratum | Repository | Specification | Method |
|---|---|---|---|---|
| pr_1381cd4ddb3f | incorporated | jenspfahl/anotherpass | KeyStoreSpec | SecretService.getAndroidSecretKey |
| pr_06ff0c1fc96c | incorporated | ounben/AMARadio | MessageDigestSpec | Utils.md5 |
| pr_fff072cb8953 | incorporated | Crustack/NotallyX | MessageDigestSpec | IOExtensionsKt.md5Hash |
| pr_6d0a3cf73013 | open | Ashinch/ReadYou | SSLContextSpec | OkHttpClientModuleKt.setupSsl |
| pr_9215f97597a6 | open | schorschii/Droid_SCEP | KeyPairGeneratorSpec | ScepClient.CertReq |
| pr_013d2748f3f8 | open | yogeshpaliyal/KeyPass | CipherSpec | CryptoManager.encrypt |
| pr_7d98a07e751d | open | thatSFguy/meshcore-mobile-app | CipherSpec, KeyGeneratorSpec | KeystoreSecretVault.seal |
| pr_2b8cb7f6653b | open | vauth/salty-app | CipherSpec, PBEKeySpecSpec | HashUtils.encode |
| pr_ac1a8dd4d680 | closed | christianrowlands/android-network-survey | KeyStoreSpec | CryptoManager.getOrCreateKey |
| pr_39bba5f1270f | closed | vitorpamplona/amethyst | GCMParameterSpecSpec | SecretEncryption.decrypt |
| co_2aaa72c51c14 | no pull request | M66B/FairEmail | MessageDigestSpec | Helper.getFingerprint |
| co_0b7656970a91 | no pull request | StellarSand/Password-Monitor | MessageDigestSpec | AppModuleKt.appModule$lambda$0$3 |
| co_911173ce3742 | no pull request | paroj/DSub2000 | MessageDigestSpec | Util.md5Hex |
| co_ed824f6818ef | no pull request | treehouses/remote | IvParameterSpecSpec, SecretKeySpecSpec | Encryptor.encrypt |
| co_f637c4b8467e | no pull request | ThHSzR/winterhold | PBEKeySpecSpec | WebAccessUsers$Companion.derive |
| co_737920a862cd | no pull request | Giton22/kyllene | SSLContextSpec | ClientCerts_androidKt.tlsContext |
| co_3c8e59dbbfb4 | no pull request | CriticalMaps/criticalmaps-android | MessageDigestSpec | AeSimpleSHA1.SHA1 |
| co_0a32f516feb2 | no pull request | chrismiceli/motp | MacSpec, SecretKeySpecSpec | TOTP.hmac_sha |
| co_9da181fd6978 | no pull request | chrismiceli/motp | MessageDigestSpec | `MD5.<init>` |
| co_bdc0d1804c88 | our pull request closed | VREMSoftwareDevelopment/WifiAnalyzer | MessageDigestSpec | AccessPointsAdapterData.calculateChildType |

## Table IV

Table IV = `outputs/comparison_20261113/judges/tabela_option_a.md` (rows S, O, T, TP, SP2, C), printed by
`judges/tabulate_option_a.py`, except C's cost per run (US$ 0.10 Flex / 0.19 at list price), taken from
`judges/tabela_final_k3.md` (`outputs/comparison_20261113/cost_k3.py`). Unacceptable pull requests = proposed -
accepted in the full reading: C 31 - 28 = 3, TP 38 - 28 = 10, SP2 46 - 32 = 14.

Rule for fixes already at the tip (set after the v3 results, `preregistrations/preregistro_gabarito_v3_20261116.md`;
it applies to every arm): a pull request whose target already had the fix is judged by the patch alone
(r2 >= 2, no text). Without it, C has 25 of 31 accepted in the full reading (6 unacceptable) and SP2 31 of 46
(15); TP is unchanged. The 3 it adds to C are runs of pr_1381cd4ddb3f (ANOTHERpass), where the principal judge
gave r2 = 0 in the patch-only reading and RVSec still reported the violation on the patched APK. C's 11
"already fixed or code gone" cards are AMARadio 4, ANOTHERpass 4, NotallyX 3 (`raw_outcome` = "correção não
aplicável: código mudou upstream", arm C, in `judges/cards_k3/key.json`; arm D has 2 more). In all four
ANOTHERpass runs the port ended as `PORT_ALREADY_FIXED_UNCONFIRMED`
(`frozen_runs_20261113/c_arm_k3/pr_1381cd4ddb3f/rK/application_results/execution_report.json`): an
unconfirmed "already fixed".

## Leakage check

During preparation, C's port review once received the unit's own maintainer response (pr_1381cd4ddb3f).
Checked on November 29 in the k3 runs: no file of `frozen_runs_20261113/c_arm_k3/pr_1381cd4ddb3f/r1`-`r4`
contains the ANOTHERpass maintainer's comment ("I was not aware of this best practise"); its 17 occurrences
are all prompt logs of `c_arm_k3/pr_ac1a8dd4d680` r1-r4 (Network Survey, another repository with the same
specification, which the design allows).

## Not reported

These files are kept for completeness; no number in the paper uses them.

| Material | Where | Why it is not reported |
|---|---|---|
| OP arm (Codex CLI with `gpt-6.1-sol`, given the process), 25 runs | `outputs/comparison_20261113/runs/*/OP_r*` | dropped on November 17, before any of its runs was judged, when the subscription quota ran out |
| SP arm (first version of SP2), 9 runs | `outputs/comparison_20261113/runs/*/SP_r*` | the model's safeguards stopped its prompt; replaced by SP2 |
| D arm (Cognalys with Claude Sonnet), 17 of 40 runs | `00_method_and_sample/outputs/comparison_20261113/cognalys_d_arm_k3` | partial, not compared |
| Readings with the second version of the answer key | `00_method_and_sample/outputs/comparison_20261113/judges/phase2_v2_k3` | the answer key was corrected; only the final version is used |
| Design of November 11 (28 units, paired test, human calibration) | `00_method_and_sample/docs/especificacoes/ESPEC_COMPARACAO.md` | reduced to 20 units with descriptive counts to limit cost |
