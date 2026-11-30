# Origin of the pull requests and issues

This file lists the 49 pull requests and 10 issues the paper counts for RVSec findings, with a link to each, its state on November 23, 2026 (the date the paper reports), where its finding came from, and the run folder in this repository that produced it. It is generated from `data/paper_data/prs_publicados_49.csv` and `03_RQ3_pull_requests_and_issues/pr_states_20261123.csv`.

## Origins

As in the paper (Table I), each pull request is assigned to **the run that produced it**:

- **Our earlier runs** (Aug. 8 – Sep. 16, 2026): Cognalys runs on RVSec reports that predate the campaign.
- **The RVSec group's campaign**: the RVSec runs over 163 F-Droid applications by the group of Costa, Miranda, and Bonifácio; the same data supply the 34 findings of the case study.
- **Our RVSec queues** (Oct. 16 – Nov. 7, 2026): applications chosen, built, and run under RVSec in this work (one run per application, 600 s, Monkey and APE, cryptographic and TLS specifications).

### Pull requests by origin, state on November 23, 2026

| Origin | Pull requests | Incorporated | Closed | Open |
|---|---:|---:|---:|---:|
| our earlier runs (Aug. 8 – Sep. 16) | 15 | 6 | 4 | 5 |
| runs on the group's campaign data (after Sep. 16) | 8 | 4 | 1 | 3 |
| our RVSec queues (Oct. 16 – Nov. 7) | 26 | 12 | 5 | 9 |
| **Total** | **49** | **22** | **10** | **17** |

Eight of the 15 pull requests from our earlier runs address findings of the case study, which the campaign reported again (the *Case-study finding* column below). Counting them with the campaign, 16 pull requests address case-study findings: 6 incorporated, 5 closed, and 5 open.

## The 49 pull requests

*Run folder* is the run that opened the pull request: the folder holding its earliest creation record under `pull_requests/`. In queue folders only that run is kept, beside the RVSec report at the folder root. Four pull requests opened on August 8–11 (Nextcloud Cookbook #204, RedReader #1373, BetterUntis #515, HTTP Shortcuts #576) have no creation record in any run folder, so their run folder is not given.

States on November 23, 2026. *Run* is the run that produced the pull request. *Case-study finding* says whether it addresses one of the 34 case-study findings, matched by APK, class, method, and specification. BombusMod #316 was applied by hand by the maintainer and counts as incorporated.

| # | Pull request | State | Run | Case-study finding | Specification | Run folder |
|---:|---|---|---|---|---|---|
| 1 | [bitcraze/crazyflie-android-client #103](https://github.com/bitcraze/crazyflie-android-client/pull/103) | incorporated | earlier | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260902_134852` |
| 2 | [BombusMod/BombusMod #316](https://github.com/BombusMod/BombusMod/pull/316) | incorporated | earlier | no | Closeable_MeaninglessClose | `03_RQ3_pull_requests_and_issues/outputs/run_20260915_202333` |
| 3 | [lneugebauer/nextcloud-cookbook #204](https://github.com/lneugebauer/nextcloud-cookbook/pull/204) | incorporated | earlier | yes | SSLContextSpec | — |
| 4 | [nextcloud/news-android #1716](https://github.com/nextcloud/news-android/pull/1716) | incorporated | earlier | no | KeyStoreSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260911_142753` |
| 5 | [paroj/DSub2000 #160](https://github.com/paroj/DSub2000/pull/160) | incorporated | earlier | yes | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260830_145404` |
| 6 | [Waboodoo/HTTP-Shortcuts #576](https://github.com/Waboodoo/HTTP-Shortcuts/pull/576) | incorporated | earlier | no | SSLContextSpec (recovered from a recorded source, see note) | — |
| 7 | [QuantumBadger/RedReader #1373](https://github.com/QuantumBadger/RedReader/pull/1373) | closed | earlier | yes | MessageDigestSpec | — |
| 8 | [SapuSeven/BetterUntis #515](https://github.com/SapuSeven/BetterUntis/pull/515) | closed | earlier | yes | MessageDigestSpec | — |
| 9 | [VREMSoftwareDevelopment/WiFiAnalyzer #618](https://github.com/VREMSoftwareDevelopment/WiFiAnalyzer/pull/618) | closed | earlier | yes | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260824_112933` |
| 10 | [Wilm0r/giggity #543](https://github.com/Wilm0r/giggity/pull/543) | closed | earlier | yes | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260906_080507` |
| 11 | [aivanovski/keepassvault #347](https://github.com/aivanovski/keepassvault/pull/347) | open | earlier | yes | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260915_124127` |
| 12 | [binwiederhier/ntfy-android #184](https://github.com/binwiederhier/ntfy-android/pull/184) | open | earlier | no | Collections_SynchronizedMap | `03_RQ3_pull_requests_and_issues/outputs/run_20260811_172718` |
| 13 | [etesync/android #301](https://github.com/etesync/android/pull/301) | open | earlier | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260829_224334` |
| 14 | [nelenkov/wwwjdic #115](https://github.com/nelenkov/wwwjdic/pull/115) | open | earlier | no | Closeable_MeaninglessClose | `03_RQ3_pull_requests_and_issues/outputs/run_20260915_202333` |
| 15 | [spacecowboy/Feeder #1210](https://github.com/spacecowboy/Feeder/pull/1210) | open | earlier | yes | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20260902_002440` |
| 16 | [freeotp/freeotp-android #521](https://github.com/freeotp/freeotp-android/pull/521) | incorporated | campaign | yes | CipherSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/later_reanalyses/subset_revisao_lacunas` |
| 17 | [freeotp/freeotp-android #524](https://github.com/freeotp/freeotp-android/pull/524) | incorporated | campaign | yes | CipherSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/later_reanalyses/subset_revisao_lacunas_v7` |
| 18 | [leekleak/traffic-light #238](https://github.com/leekleak/traffic-light/pull/238) | incorporated | campaign | yes | KeyStoreSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/run2` |
| 19 | [tokn-authenticator/tokn #138](https://github.com/tokn-authenticator/tokn/pull/138) | incorporated | campaign | yes | KeyStoreSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/run2` |
| 20 | [christianrowlands/android-network-survey #154](https://github.com/christianrowlands/android-network-survey/pull/154) | closed | campaign | yes | KeyStoreSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/run2` |
| 21 | [Crazy-Marvin/MetadataRemover #264](https://github.com/Crazy-Marvin/MetadataRemover/pull/264) | open | campaign | yes | SecureRandomSpec | `03_RQ3_pull_requests_and_issues/outputs/run_20261010_200449` |
| 22 | [michaelWuensch/BitBanana #184](https://github.com/michaelWuensch/BitBanana/pull/184) | open | campaign | yes | PBEKeySpecSpec | `01_RQ1_adjudication/outputs/exp_final_20261019/subset_bitbanana_scope6` |
| 23 | [schorschii/Droid_SCEP #2](https://github.com/schorschii/Droid_SCEP/pull/2) | open | campaign | yes | KeyPairGeneratorSpec | `03_RQ3_pull_requests_and_issues/outputs/rerun_correcoes_20261022/run` |
| 24 | [Crustack/NotallyX #1167](https://github.com/Crustack/NotallyX/pull/1167) | incorporated | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_notallyx_20261028/run_v7` |
| 25 | [FliegendeWurst/TriliumDroid #177](https://github.com/FliegendeWurst/TriliumDroid/pull/177) | incorporated | queues | no | KeyManagerFactorySpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_eu_fliegendewurst_triliumdroid_20261105/run` |
| 26 | [gigabytedevelopers/CometOTP #114](https://github.com/gigabytedevelopers/CometOTP/pull/114) | incorporated | queues | no | CipherSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_com_gigabytedevelopersinc_app_CometOTP_20261107/run` |
| 27 | [jenspfahl/ANOTHERpass #103](https://github.com/jenspfahl/ANOTHERpass/pull/103) | incorporated | queues | no | KeyStoreSpec | `03_RQ3_pull_requests_and_issues/outputs/rerun_correcoes_20261022/run` |
| 28 | [jimvixx/ShortMessageSecure #83](https://github.com/jimvixx/ShortMessageSecure/pull/83) | incorporated | queues | no | KeyGeneratorSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_misuse_20261016/run` |
| 29 | [jimvixx/ShortMessageSecure #89](https://github.com/jimvixx/ShortMessageSecure/pull/89) | incorporated | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_misuse_20261016/run_v3` |
| 30 | [mouse233/localsend-kotlin #58](https://github.com/mouse233/localsend-kotlin/pull/58) | incorporated | queues | no | KeyStoreSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_localsendkotlin_20261029/run_v5` |
| 31 | [ounben/AMARadio #122](https://github.com/ounben/AMARadio/pull/122) | incorporated | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_misuse3_20261016/run6` |
| 32 | [session-foundation/session-android #2241](https://github.com/session-foundation/session-android/pull/2241) | incorporated | queues | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_tls_20261015/session_20261015` |
| 33 | [thatSFguy/meshcore-mobile-app #10](https://github.com/thatSFguy/meshcore-mobile-app/pull/10) | incorporated | queues | no | CipherSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_io_github_thatsfguy_meshcore_native_20261105/run` |
| 34 | [thuryn/your-local-weather #209](https://github.com/thuryn/your-local-weather/pull/209) | incorporated | queues | no | SecretKeyFactorySpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_org_thosp_yourlocalweather_20261101/run_v5` |
| 35 | [wolpi/prim-ftpd #453](https://github.com/wolpi/prim-ftpd/pull/453) | incorporated | queues | no | SecretKeySpecSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_primftpd_20261031/run_v3` |
| 36 | [idunnololz/summit #54](https://github.com/idunnololz/summit/pull/54) | closed | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_misuse5_20261017/run` |
| 37 | [ItzSkyeYT/InterTune #52](https://github.com/ItzSkyeYT/InterTune/pull/52) | closed | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_intertune_20261027/run_v5` |
| 38 | [javalc6/rssreader #4](https://github.com/javalc6/rssreader/pull/4) | closed | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_misuse_20261016/rssreader` |
| 39 | [vitorpamplona/amethyst #4642](https://github.com/vitorpamplona/amethyst/pull/4642) | closed | queues | no | GCMParameterSpecSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_amethyst_20261024/run` |
| 40 | [woheller69/whoBIRD #144](https://github.com/woheller69/whoBIRD/pull/144) | closed | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_whobird_20261018/run9` |
| 41 | [0xZhangKe/Fread #168](https://github.com/0xZhangKe/Fread/pull/168) | open | queues | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_tls_20261015/rerun_20261015` |
| 42 | [orgzly-revived/orgzly-android-revived #1121](https://github.com/orgzly-revived/orgzly-android-revived/pull/1121) | open | queues | no | MessageDigestSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_orgzlyrevived_20261025/run_v2` |
| 43 | [patzly/grocy-android #1012](https://github.com/patzly/grocy-android/pull/1012) | open | queues | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_grocy_20261022/run_v2` |
| 44 | [patzly/grocy-android #1013](https://github.com/patzly/grocy-android/pull/1013) | open | queues | no | KeyStoreSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_grocy_20261022/run_v6` |
| 45 | [PrivacyDragon/Bookwyrm_Android #29](https://github.com/PrivacyDragon/Bookwyrm_Android/pull/29) | open | queues | no | GCMParameterSpecSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_bookwyrm_20261031/run` |
| 46 | [ReadYouApp/ReadYou #1334](https://github.com/ReadYouApp/ReadYou/pull/1334) | open | queues | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_readyou_20261018/run3` |
| 47 | [Vauth/salty-app #6](https://github.com/Vauth/salty-app/pull/6) | open | queues | no | CipherSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_salty_20261022/run_v3` |
| 48 | [yogeshpaliyal/KeyPass #1252](https://github.com/yogeshpaliyal/KeyPass/pull/1252) | open | queues | no | CipherSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_keypass_20261025/run` |
| 49 | [zfdang/zSMTH-Android #66](https://github.com/zfdang/zSMTH-Android/pull/66) | open | queues | no | SSLContextSpec | `03_RQ3_pull_requests_and_issues/outputs/rvsec_sslctx_20261017/run8` |

HTTP Shortcuts #576 has no finding identity in the inventory; its specification, SSLContextSpec, is the one the dynamic validation fixed from a recorded source (`07_RQ7_dynamic_validation/outputs/dynamic_validation_20261114/pr_cases_desvio6.json`; the pull request's branch is `fix/configuretls-sslcontextspec-20260809143627-5f4e475a`). With it, SSLContextSpec counts 5 incorporated, 0 closed, 7 open, as in the paper.

## The 10 issues

States as collected on November 18, 2026. By the run that produced them, five come from our earlier runs, three from runs on the campaign data, and two from our queues (paper, Table II). The 23 issues opened on August 4, 2026, while testing the pipeline with a local model, are left out of every count.

*Run folder* is the run holding the issue's earliest creation record; OpenBible2 #190, criticalmaps #379, and RedReader #1394 have none.

| # | Issue | Opened | State | Run | Kind | Run folder |
|---:|---|---|---|---|---|---|
| 1 | [SchweGELBin/OpenBible2 #190](https://github.com/SchweGELBin/OpenBible2/issues/190) | 2026-08-08 | closed | earlier | reports a finding without a safe fix | — |
| 2 | [criticalmaps/criticalmaps-android #379](https://github.com/criticalmaps/criticalmaps-android/issues/379) | 2026-08-08 | closed | earlier | reports a finding without a safe fix | — |
| 3 | [criticalmaps/criticalmaps-android #380](https://github.com/criticalmaps/criticalmaps-android/issues/380) | 2026-08-19 | open | earlier | reports a finding without a safe fix | `03_RQ3_pull_requests_and_issues/outputs/run_20260819_105403` |
| 4 | [BombusMod/BombusMod #317](https://github.com/BombusMod/BombusMod/issues/317) | 2026-09-16 | closed | earlier | asks whether a pull request would be welcome | `03_RQ3_pull_requests_and_issues/outputs/run_20260915_202333` |
| 5 | [nelenkov/wwwjdic #116](https://github.com/nelenkov/wwwjdic/issues/116) | 2026-09-16 | closed | earlier | asks whether a pull request would be welcome | `03_RQ3_pull_requests_and_issues/outputs/run_20260915_202333` |
| 6 | [AEFeinstein/mtg-familiar #669](https://github.com/AEFeinstein/mtg-familiar/issues/669) | 2026-10-20 | closed | campaign | reports a finding without a safe fix | `01_RQ1_adjudication/outputs/exp_final_20261019/later_reanalyses/subset_issues` |
| 7 | [paroj/DSub2000 #177](https://github.com/paroj/DSub2000/issues/177) | 2026-10-20 | closed | campaign | reports a finding without a safe fix | `01_RQ1_adjudication/outputs/exp_final_20261019/later_reanalyses/subset_issues` |
| 8 | [QuantumBadger/RedReader #1394](https://github.com/QuantumBadger/RedReader/issues/1394) | 2026-10-21 | open | campaign | reports a finding without a safe fix | — |
| 9 | [ELowry/DNSToggle #73](https://github.com/ELowry/DNSToggle/issues/73) | 2026-11-05 | closed | queues | reports a finding without a safe fix | `03_RQ3_pull_requests_and_issues/outputs/rvsec_com_ericlowry_dnstoggle_20261104/run` |
| 10 | [evilbunny2008/WeeWXWeatherApp #51](https://github.com/evilbunny2008/WeeWXWeatherApp/issues/51) | 2026-11-05 | closed | queues | reports a finding without a safe fix | `03_RQ3_pull_requests_and_issues/outputs/rvsec_com_odiousapps_weewxweather_20261104/run_v2` |
