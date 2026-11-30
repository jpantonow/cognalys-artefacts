# Estatísticas — run_20261010_200449

Findings: 109. Execuções lidas: run_20261006_223750, run_20261010_200449.

## 1. Visão geral

- **Findings:** 109 em **52 apps** (15 especificações).
- **Findings por app:** mínimo 1, mediana 2, máximo 11.
- **Origem do código:** library 76 (69.7%), app 33 (30.3%)
- **Outcome do pacote:** primary 90 (82.6%), severe-constant 8 (7.3%), undecided 8 (7.3%), severe-trust-all 3 (2.8%)
- **Label do monitor:** violation 86 (78.9%), not-observed 16 (14.7%), sequence 4 (3.7%), application-manager 3 (2.8%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 56 | 51.4% |
| CipherSpec | 18 | 16.5% |
| SecretKeySpecSpec | 8 | 7.3% |
| SSLContextSpec | 5 | 4.6% |
| IvParameterSpecSpec | 5 | 4.6% |
| KeyStoreSpec | 4 | 3.7% |
| GCMParameterSpecSpec | 3 | 2.8% |
| PBEKeySpecSpec | 2 | 1.8% |
| SecretKeyFactorySpec | 2 | 1.8% |
| SSLEngineSpec | 1 | 0.9% |
| MacSpec | 1 | 0.9% |
| AlgorithmParametersSpec | 1 | 0.9% |
| SignatureSpec | 1 | 0.9% |
| KeyPairGeneratorSpec | 1 | 0.9% |
| SecureRandomSpec | 1 | 0.9% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 5 | 4.6% | 2.0%–10.3% |
| correção gerada, sem PR | 7 | 6.4% | 3.1%–12.7% |
| correção não aplicável: código mudou upstream | 3 | 2.8% | 0.9%–7.8% |
| correção não aplicável: arquivo fora do branch de destino | 2 | 1.8% | 0.5%–6.4% |
| issue para o mantenedor do app | 10 | 9.2% | 5.1%–16.1% |
| issue para a biblioteca | 10 | 9.2% | 5.1%–16.1% |
| violação confirmada sem correção segura | 15 | 13.8% | 8.5%–21.5% |
| falso positivo reconhecido | 11 | 10.1% | 5.7%–17.2% |
| evidência insuficiente | 21 | 19.3% | 13.0%–27.7% |
| não analisado | 25 | 22.9% | 16.0%–31.7% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| não analisado | biblioteca sem código nem bytecode | 24 |
| issue para a biblioteca | square/okio | 8 |
| correção não aplicável: código mudou upstream | ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH | 3 |
| issue para a biblioteca | firebase/firebase-android-sdk | 2 |
| correção não aplicável: arquivo fora do branch de destino | SOURCE_FILE_ABSENT_FROM_BASE_BRANCH | 2 |
| correção gerada, sem PR | build: failed (verified_preexisting_build_failure) | 2 |
| issue para o mantenedor do app | QuantumBadger/RedReader | 2 |
| correção gerada, sem PR | aplicação: ORIGINAL_CODE_NOT_FOUND:app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java | 1 |
| issue para o mantenedor do app | christianrowlands/android-network-survey | 1 |
| issue para o mantenedor do app | leekleak/traffic-light | 1 |
| não analisado | método não encontrado no código | 1 |
| issue para o mantenedor do app | StellarSand/Password-Monitor | 1 |
| correção gerada, sem PR | aplicação: ORIGINAL_CODE_NOT_FOUND:app/src/test/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterDataTest.kt | 1 |
| issue para o mantenedor do app | CriticalMaps/criticalmaps-android | 1 |
| issue para o mantenedor do app | paroj/DSub2000 | 1 |
| correção gerada, sem PR | build: failed (generated_patch) | 1 |
| correção gerada, sem PR | build: failed (sem atribuição) | 1 |
| issue para o mantenedor do app | freeotp/freeotp-android | 1 |
| issue para o mantenedor do app | mtotschnig/MyExpenses | 1 |
| issue para o mantenedor do app | AEFeinstein/mtg-familiar | 1 |
| correção gerada, sem PR | build: timeout (build_timeout) | 1 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| não analisado | 1 | 24 | 25 |
| evidência insuficiente | 3 | 18 | 21 |
| violação confirmada sem correção segura | 0 | 15 | 15 |
| falso positivo reconhecido | 5 | 6 | 11 |
| issue para o mantenedor do app | 9 | 1 | 10 |
| issue para a biblioteca | 0 | 10 | 10 |
| correção gerada, sem PR | 6 | 1 | 7 |
| PR pronto | 4 | 1 | 5 |
| correção não aplicável: código mudou upstream | 3 | 0 | 3 |
| correção não aplicável: arquivo fora do branch de destino | 2 | 0 | 2 |
| **total** | 33 | 76 | 109 |

### Desfecho × outcome do pacote

| desfecho | primary | severe-constant | severe-trust-all | undecided | total |
|---|---|---|---|---|---|
| não analisado | 20 | 0 | 0 | 5 | 25 |
| evidência insuficiente | 16 | 3 | 0 | 2 | 21 |
| violação confirmada sem correção segura | 15 | 0 | 0 | 0 | 15 |
| falso positivo reconhecido | 10 | 0 | 0 | 1 | 11 |
| issue para o mantenedor do app | 8 | 2 | 0 | 0 | 10 |
| issue para a biblioteca | 10 | 0 | 0 | 0 | 10 |
| correção gerada, sem PR | 5 | 2 | 0 | 0 | 7 |
| PR pronto | 2 | 1 | 2 | 0 | 5 |
| correção não aplicável: código mudou upstream | 2 | 0 | 1 | 0 | 3 |
| correção não aplicável: arquivo fora do branch de destino | 2 | 0 | 0 | 0 | 2 |
| **total** | 90 | 8 | 3 | 8 | 109 |

### Desfecho × label do monitor

| desfecho | application-manager | not-observed | sequence | violation | total |
|---|---|---|---|---|---|
| não analisado | 0 | 5 | 1 | 19 | 25 |
| evidência insuficiente | 0 | 5 | 0 | 16 | 21 |
| violação confirmada sem correção segura | 0 | 0 | 0 | 15 | 15 |
| falso positivo reconhecido | 0 | 1 | 1 | 9 | 11 |
| issue para o mantenedor do app | 0 | 2 | 2 | 6 | 10 |
| issue para a biblioteca | 0 | 0 | 0 | 10 | 10 |
| correção gerada, sem PR | 0 | 2 | 0 | 5 | 7 |
| PR pronto | 2 | 1 | 0 | 2 | 5 |
| correção não aplicável: código mudou upstream | 1 | 0 | 0 | 2 | 3 |
| correção não aplicável: arquivo fora do branch de destino | 0 | 0 | 0 | 2 | 2 |
| **total** | 3 | 16 | 4 | 86 | 109 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 109 | 100.0% | 96.6%–100.0% |
| analisado pelo LLM | 84 | 77.1% | 68.3%–84.0% |
| violação confirmada | 50 | 45.9% | 36.8%–55.2% |
| correção proposta | 18 | 16.5% | 10.7%–24.6% |
| solução gerada | 17 | 15.6% | 10.0%–23.6% |
| aplicada na worktree | 10 | 9.2% | 5.1%–16.1% |
| build ok | 5 | 4.6% | 2.0%–10.3% |
| PR pronto (commit) | 5 | 4.6% | 2.0%–10.3% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| external_dependency_candidate | 71 |
| success | 37 |
| method_not_found | 1 |

### Funil por origem

| etapa | app (n=33) | library (n=76) |
|---|---|---|
| importado | 33 (100.0%) | 76 (100.0%) |
| analisado pelo LLM | 32 (97.0%) | 52 (68.4%) |
| violação confirmada | 22 (66.7%) | 28 (36.8%) |
| correção proposta | 15 (45.5%) | 3 (3.9%) |
| solução gerada | 15 (45.5%) | 2 (2.6%) |
| aplicada na worktree | 8 (24.2%) | 2 (2.6%) |
| build ok | 4 (12.1%) | 1 (1.3%) |
| PR pronto (commit) | 4 (12.1%) | 1 (1.3%) |

### Funil por outcome do pacote

| etapa | primary (n=90) | severe-constant (n=8) | severe-trust-all (n=3) | undecided (n=8) |
|---|---|---|---|---|
| importado | 90 (100.0%) | 8 (100.0%) | 3 (100.0%) | 8 (100.0%) |
| analisado pelo LLM | 70 (77.8%) | 8 (100.0%) | 3 (100.0%) | 3 (37.5%) |
| violação confirmada | 42 (46.7%) | 5 (62.5%) | 3 (100.0%) | 0 (0.0%) |
| correção proposta | 12 (13.3%) | 3 (37.5%) | 3 (100.0%) | 0 (0.0%) |
| solução gerada | 11 (12.2%) | 3 (37.5%) | 3 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 5 (5.6%) | 3 (37.5%) | 2 (66.7%) | 0 (0.0%) |
| build ok | 2 (2.2%) | 1 (12.5%) | 2 (66.7%) | 0 (0.0%) |
| PR pronto (commit) | 2 (2.2%) | 1 (12.5%) | 2 (66.7%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | application-manager (n=3) | not-observed (n=16) | sequence (n=4) | violation (n=86) |
|---|---|---|---|---|
| importado | 3 (100.0%) | 16 (100.0%) | 4 (100.0%) | 86 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 11 (68.8%) | 3 (75.0%) | 67 (77.9%) |
| violação confirmada | 3 (100.0%) | 5 (31.2%) | 0 (0.0%) | 42 (48.8%) |
| correção proposta | 3 (100.0%) | 3 (18.8%) | 0 (0.0%) | 12 (14.0%) |
| solução gerada | 3 (100.0%) | 3 (18.8%) | 0 (0.0%) | 11 (12.8%) |
| aplicada na worktree | 2 (66.7%) | 3 (18.8%) | 0 (0.0%) | 5 (5.8%) |
| build ok | 2 (66.7%) | 1 (6.2%) | 0 (0.0%) | 2 (2.3%) |
| PR pronto (commit) | 2 (66.7%) | 1 (6.2%) | 0 (0.0%) | 2 (2.3%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 29 | 13 | 21 | 63 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 18 | 0 | 0 | 18 |
| EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX | 3 | 0 | 0 | 3 |
| **total** | 50 | 13 | 21 | 84 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| unknown | 41 |
| not_established | 28 |
| confirmed | 9 |
| non_security | 6 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| sem código | 21 | 25 | 46 |
| código-fonte | 37 | 0 | 37 |
| bytecode (cache do Gradle) | 26 | 0 | 26 |
| **total** | 84 | 25 | 109 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 25 | 9 | 3 | 37 |
| bytecode (cache do Gradle) | 16 | 4 | 6 | 26 |
| sem código | 9 | 0 | 12 | 21 |
| **total** | 50 | 13 | 21 | 84 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 36 | 0 | 11 | 47 |
| CipherSpec | 1 | 4 | 4 | 9 |
| IvParameterSpecSpec | 3 | 0 | 2 | 5 |
| SecretKeySpecSpec | 1 | 1 | 3 | 5 |
| SSLContextSpec | 4 | 0 | 0 | 4 |
| KeyStoreSpec | 0 | 3 | 0 | 3 |
| SecretKeyFactorySpec | 1 | 1 | 0 | 2 |
| PBEKeySpecSpec | 2 | 0 | 0 | 2 |
| AlgorithmParametersSpec | 0 | 1 | 0 | 1 |
| GCMParameterSpecSpec | 0 | 1 | 0 | 1 |
| SSLEngineSpec | 0 | 1 | 0 | 1 |
| KeyPairGeneratorSpec | 0 | 1 | 0 | 1 |
| SecureRandomSpec | 1 | 0 | 0 | 1 |
| SignatureSpec | 0 | 0 | 1 | 1 |
| MacSpec | 1 | 0 | 0 | 1 |
| **total** | 50 | 13 | 21 | 84 |

### Motivos de não análise

| motivo | n |
|---|---|
| biblioteca sem código nem bytecode | 24 |
| método não encontrado no código | 1 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| de.lukasneugebauer.nextcloudcookbook_62 | configureTrustAllCertificates | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | PBEKeySpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | FAILED | – | não | – | – |  |  |
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | SecretKeyFactorySpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 4 | +172/-7 | Use the explicitly allowlisted PBKDF2 HMAC-SHA-256 PRF |  |
| com.sapuseven.untis_29198884 | getCacheFile | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| com.schwegelbin.openbible_46 | getChecksum | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| com.vrem.wifianalyzer_71 | calculateChildType | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | FAILED | – | não | – | – |  |  |
| com.vrem.wifianalyzer_71 | calculateGraphType | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +33/-11 | Remove MessageDigest from the runtime discriminator |  |
| eu.faircode.email_2322 | getFingerprint | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 1 | +1/-1 | Replace only the delegated weak algorithm literal with SHA-256 |  |
| net.gaast.giggity_769 | hashCode | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| org.cry.otp_31 | <init> | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 4 | +8/-8 | Remove the MD5-named implementation |  |
| org.cry.otp_31 | hmac_sha | MacSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 2 | +21/-13 | Fix hmac_sha |  |
| com.gelakinetic.mtgfam_99 | fetch | SecretKeySpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +23/-1 | Fix fetch |  |
| com.ivanovsky.passnotes_11700 | createHttpClient | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success_app_module_only | sim | 2 | +53/-39 | Use KeyManagerFactory- |  |
| com.nononsenseapps.feeder.play_4025 | trustAllCerts | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +3/-40 | Remove the all-trusting X509TrustManager |  |
| github.paroj.dsub2000_217 | <init> | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| org.totschnig.myexpenses_858 | <init> | IvParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | timeout | não | 2 | +55/-11 | Address IvParameterSpecSpec finding in AESObfuscator constructor |  |
| rocks.poopjournal.metadataremover_20020 | <clinit> | SecureRandomSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 1 | +1/-1 | Remove predictable caller-supplied seed bytes |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| app.pachli_50 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| cc.sovellus.vrcaa_300007 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| com.cointrend_10304 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| com.craxiom.networksurvey_114 | getOrCreateKey | KeyStoreSpec | app | christianrowlands/android-network-survey | collateral_constraint_violation |
| com.ds.avare_404 | hash | MessageDigestSpec | biblioteca | firebase/firebase-android-sdk | no_safe_fix |
| com.leekleak.trafficlight_38 | getSecretKey | KeyStoreSpec | app | leekleak/traffic-light | collateral_constraint_violation |
| com.nononsenseapps.feeder.play_4025 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| com.password.monitor_102 | invokeSuspend | MessageDigestSpec | app | StellarSand/Password-Monitor | no_safe_fix |
| com.tananaev.passportreader_22 | hash | MessageDigestSpec | biblioteca | firebase/firebase-android-sdk | no_safe_fix |
| de.stephanlindauer.criticalmaps_104 | SHA1 | MessageDigestSpec | app | CriticalMaps/criticalmaps-android | no_safe_fix |
| github.paroj.dsub2000_217 | md5Hex | MessageDigestSpec | app | paroj/DSub2000 | no_safe_fix |
| net.phbwt.paperwork_1003007 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| org.fedorahosted.freeotp_48 | encrypt | CipherSpec | app | freeotp/freeotp-android | no_safe_fix |
| org.openhab.habdroid_589 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| org.quantumbadger.redreader_117 | sha1 | MessageDigestSpec | app | QuantumBadger/RedReader | no_safe_fix |
| org.totschnig.myexpenses_858 | <init> | PBEKeySpecSpec | app | mtotschnig/MyExpenses | generation_blocked |
| org.wikipedia_50595 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| ua.com.radiokot.photoprism_67 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |
| com.gelakinetic.mtgfam_99 | fetch | IvParameterSpecSpec | app | AEFeinstein/mtg-familiar | no_safe_fix |
| org.quantumbadger.redreader_117 | parseConfig | IvParameterSpecSpec | app | QuantumBadger/RedReader | no_safe_fix |

## 6. Apps

≥1 confirmado: 34 de 52 apps, ≥1 issue: 19 de 52 apps, ≥1 correção proposta: 14 de 52 apps, ≥1 PR pronto: 5 de 52 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.tananaev.passportreader_22 | 11 | 0 | 11 | 5 | 0 | 0 | 1 |  |  |  |
| org.glpi.inventory.agent_39469 | 6 | 0 | 5 | 2 | 0 | 0 | 0 |  |  |  |
| com.sakethh.linkora_50 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| app.michaelwuensch.bitbanana_79 | 4 | 2 | 2 | 2 | 2 | 1 | 0 |  |  |  |
| com.craxiom.networksurvey_114 | 3 | 1 | 3 | 2 | 0 | 0 | 1 |  |  |  |
| com.ds.avare_404 | 3 | 0 | 3 | 1 | 0 | 0 | 1 |  |  |  |
| com.ivanovsky.passnotes_11700 | 3 | 1 | 3 | 3 | 1 | 1 | 0 |  |  |  |
| com.serwylo.retrowars_70 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| org.cry.otp_31 | 3 | 3 | 3 | 2 | 2 | 0 | 0 |  |  |  |
| org.openhab.habdroid_589 | 3 | 0 | 3 | 1 | 0 | 0 | 1 |  |  |  |
| org.quantumbadger.redreader_117 | 3 | 3 | 3 | 2 | 0 | 0 | 2 |  |  |  |
| org.totschnig.myexpenses_858 | 3 | 0 | 3 | 2 | 2 | 0 | 1 |  |  |  |
| org.fossify.notes_13 | 2 | 0 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| app.maskan.chat_90 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.absinthe.libchecker_2671 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.afkanerd.deku_83 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.etesync.syncadapter_20700 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.hegocre.nextcloudpasswords_38 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.nononsenseapps.feeder.play_4025 | 2 | 0 | 2 | 2 | 1 | 1 | 1 |  |  |  |
| com.password.monitor_102 | 2 | 2 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| com.sapuseven.untis_29198884 | 2 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| com.tk.quicksearch_65 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.vrem.wifianalyzer_71 | 2 | 2 | 2 | 2 | 2 | 1 | 0 |  |  |  |
| dev.dettmer.simplenotes_41 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| github.paroj.dsub2000_217 | 2 | 2 | 2 | 2 | 1 | 0 | 1 |  |  |  |
| org.css_apps_m3.password_manager_16 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| org.fedorahosted.freeotp_48 | 2 | 2 | 2 | 1 | 0 | 0 | 1 |  |  |  |
| rocks.poopjournal.metadataremover_20020 | 2 | 1 | 2 | 1 | 1 | 0 | 0 |  |  |  |
| systems.sieber.droid_scep_7 | 2 | 1 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.gelakinetic.mtgfam_99 | 2 | 2 | 2 | 2 | 1 | 1 | 1 |  |  |  |
| io.treehouses.remote_6098 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| de.lukasneugebauer.nextcloudcookbook_62 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| ch.rmy.android.http_shortcuts_1104060001 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| app.pachli_50 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| cc.sovellus.vrcaa_300007 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| com.cointrend_10304 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| com.flxrs.dankchat_40038 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| com.leekleak.trafficlight_38 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |  |  |  |
| com.schwegelbin.openbible_46 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| com.smartpack.packagemanager_79 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| com.starry.myne_500 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| de.stephanlindauer.criticalmaps_104 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| eu.darken.sdmse_10705000 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| eu.faircode.email_2322 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| me.diamondforge.tokn_19 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| me.testcase.ognarviewer_25 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| net.gaast.giggity_769 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| net.phbwt.paperwork_1003007 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| org.nqmgaming.aneko_34 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| org.wikipedia_50595 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| ua.com.radiokot.photoprism_67 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| com.beemdevelopment.aegis_81 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 32 | 22 | 7 | 3 |
| library | 52 | 28 | 6 | 18 |

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 70 | 42 | 12 | 16 |
| severe-constant | 8 | 5 | 0 | 3 |
| severe-trust-all | 3 | 3 | 0 | 0 |
| undecided | 3 | 0 | 1 | 2 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 3 | 3 | 0 | 0 |
| not-observed | 11 | 5 | 1 | 5 |
| sequence | 3 | 0 | 3 | 0 |
| violation | 67 | 42 | 9 | 16 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_20261006_223750 × run_20261010_200449 | 84 | 70 (83.3%) | 58 (69.0%) | 0.48 |

Atenção: se o código do pipeline mudou entre as execuções, a diferença mistura o efeito das mudanças com a variação do LLM. Para medir só a variação, compare execuções com o código congelado.

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 5 |
| falha pré-existente na base | 1 |
| causada pelo patch | 1 |
| não classificada | 1 |
| timeout | 1 |
| ambiente: processador de anotações | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| app.michaelwuensch.bitbanana_79.apk | :app:assembleDebugAndroidTest | success | – | sucesso |
| com.gelakinetic.mtgfam_99.apk | assembleDebug | success | – | sucesso |
| com.ivanovsky.passnotes_11700.apk | :app:compileAutomationDebugSources | success_app_module_only | – | sucesso |
| com.nononsenseapps.feeder.play_4025.apk | :app:assembleFdroidDebug | success | – | sucesso |
| com.vrem.wifianalyzer_71.apk | :app:testDebugUnitTest | success | – | sucesso |
| eu.faircode.email_2322.apk | :app:assembleAmazonDebug | failed | verified_preexisting_build_failure | falha pré-existente na base |
| org.cry.otp_31.apk | :app:testDebugUnitTest | failed | generated_patch | causada pelo patch |
| org.cry.otp_31.apk | :app:testDebugUnitTest | failed | – | não classificada |
| org.totschnig.myexpenses_858.apk | :myExpenses:assembleExternDebug | timeout | build_timeout | timeout |
| rocks.poopjournal.metadataremover_20020.apk | assembleDebug | failed | verified_preexisting_build_failure | ambiente: processador de anotações |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_20261010_200449 | 109 | 523 | 0 | 5.3 | 7.8 | 3.1 | 11.7 |
