# Estatísticas — run

Findings: 34. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 34 em **23 apps** (13 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 3.
- **Origem do código:** app 33 (97.1%), library 1 (2.9%)
- **Outcome do pacote:** primary 23 (67.6%), severe-constant 5 (14.7%), severe-trust-all 3 (8.8%), undecided 3 (8.8%)
- **Label do monitor:** violation 20 (58.8%), not-observed 8 (23.5%), sequence 3 (8.8%), application-manager 3 (8.8%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 12 | 35.3% |
| SSLContextSpec | 4 | 11.8% |
| SecretKeySpecSpec | 4 | 11.8% |
| KeyStoreSpec | 3 | 8.8% |
| IvParameterSpecSpec | 3 | 8.8% |
| PBEKeySpecSpec | 1 | 2.9% |
| SecretKeyFactorySpec | 1 | 2.9% |
| MacSpec | 1 | 2.9% |
| AlgorithmParametersSpec | 1 | 2.9% |
| CipherSpec | 1 | 2.9% |
| KeyPairGeneratorSpec | 1 | 2.9% |
| SecureRandomSpec | 1 | 2.9% |
| GCMParameterSpecSpec | 1 | 2.9% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| issue para o mantenedor do app | 4 | 11.8% | 4.7%–26.6% |
| contrato externo impede a correção | 1 | 2.9% | 0.5%–14.9% |
| falso positivo reconhecido | 7 | 20.6% | 10.3%–36.8% |
| evidência insuficiente | 2 | 5.9% | 1.6%–19.1% |
| não analisado | 20 | 58.8% | 42.2%–73.6% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| não analisado | falha na chamada ao LLM | 20 |
| issue para o mantenedor do app | QuantumBadger/RedReader | 2 |
| issue para o mantenedor do app | christianrowlands/android-network-survey | 1 |
| issue para o mantenedor do app | CriticalMaps/criticalmaps-android | 1 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| não analisado | 19 | 1 | 20 |
| falso positivo reconhecido | 7 | 0 | 7 |
| issue para o mantenedor do app | 4 | 0 | 4 |
| evidência insuficiente | 2 | 0 | 2 |
| contrato externo impede a correção | 1 | 0 | 1 |
| **total** | 33 | 1 | 34 |

### Desfecho × outcome do pacote

| desfecho | primary | severe-constant | severe-trust-all | undecided | total |
|---|---|---|---|---|---|
| não analisado | 13 | 3 | 3 | 1 | 20 |
| falso positivo reconhecido | 4 | 1 | 0 | 2 | 7 |
| issue para o mantenedor do app | 3 | 1 | 0 | 0 | 4 |
| evidência insuficiente | 2 | 0 | 0 | 0 | 2 |
| contrato externo impede a correção | 1 | 0 | 0 | 0 | 1 |
| **total** | 23 | 5 | 3 | 3 | 34 |

### Desfecho × label do monitor

| desfecho | application-manager | not-observed | sequence | violation | total |
|---|---|---|---|---|---|
| não analisado | 3 | 4 | 0 | 13 | 20 |
| falso positivo reconhecido | 0 | 3 | 2 | 2 | 7 |
| issue para o mantenedor do app | 0 | 1 | 1 | 2 | 4 |
| evidência insuficiente | 0 | 0 | 0 | 2 | 2 |
| contrato externo impede a correção | 0 | 0 | 0 | 1 | 1 |
| **total** | 3 | 8 | 3 | 20 | 34 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 34 | 100.0% | 89.8%–100.0% |
| analisado pelo LLM | 14 | 41.2% | 26.4%–57.8% |
| violação confirmada | 4 | 11.8% | 4.7%–26.6% |
| correção proposta | 0 | 0.0% | 0.0%–10.2% |
| solução gerada | 0 | 0.0% | 0.0%–10.2% |
| aplicada na worktree | 0 | 0.0% | 0.0%–10.2% |
| build ok | 0 | 0.0% | 0.0%–10.2% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–10.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 34 |

### Funil por origem

| etapa | app (n=33) | library (n=1) |
|---|---|---|
| importado | 33 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 14 (42.4%) | 0 (0.0%) |
| violação confirmada | 4 (12.1%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por outcome do pacote

| etapa | primary (n=23) | severe-constant (n=5) | severe-trust-all (n=3) | undecided (n=3) |
|---|---|---|---|---|
| importado | 23 (100.0%) | 5 (100.0%) | 3 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 10 (43.5%) | 2 (40.0%) | 0 (0.0%) | 2 (66.7%) |
| violação confirmada | 3 (13.0%) | 1 (20.0%) | 0 (0.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | application-manager (n=3) | not-observed (n=8) | sequence (n=3) | violation (n=20) |
|---|---|---|---|---|
| importado | 3 (100.0%) | 8 (100.0%) | 3 (100.0%) | 20 (100.0%) |
| analisado pelo LLM | 0 (0.0%) | 4 (50.0%) | 3 (100.0%) | 7 (35.0%) |
| violação confirmada | 0 (0.0%) | 1 (12.5%) | 0 (0.0%) | 3 (15.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 8 | 2 | 12 |
| EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX | 2 | 0 | 0 | 2 |
| **total** | 4 | 8 | 2 | 14 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 10 |
| non_security | 4 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 14 | 20 | 34 |
| **total** | 14 | 20 | 34 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 4 | 8 | 2 | 14 |
| **total** | 4 | 8 | 2 | 14 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| IvParameterSpecSpec | 1 | 2 | 0 | 3 |
| KeyStoreSpec | 0 | 3 | 0 | 3 |
| MessageDigestSpec | 3 | 0 | 0 | 3 |
| GCMParameterSpecSpec | 0 | 1 | 0 | 1 |
| MacSpec | 0 | 1 | 0 | 1 |
| AlgorithmParametersSpec | 0 | 1 | 0 | 1 |
| CipherSpec | 0 | 0 | 1 | 1 |
| KeyPairGeneratorSpec | 0 | 0 | 1 | 1 |
| **total** | 4 | 8 | 2 | 14 |

### Motivos de não análise

| motivo | n |
|---|---|
| falha na chamada ao LLM | 20 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| com.craxiom.networksurvey_114 | getOrCreateKey | KeyStoreSpec | app | christianrowlands/android-network-survey | collateral_constraint_violation |
| de.stephanlindauer.criticalmaps_104 | SHA1 | MessageDigestSpec | app | CriticalMaps/criticalmaps-android | no_safe_fix |
| org.quantumbadger.redreader_117 | sha1 | MessageDigestSpec | app | QuantumBadger/RedReader | no_safe_fix |
| org.quantumbadger.redreader_117 | parseConfig | IvParameterSpecSpec | app | QuantumBadger/RedReader | no_safe_fix |

## 6. Apps

≥1 confirmado: 3 de 23 apps, ≥1 issue: 3 de 23 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.cry.otp_31 | 3 | 3 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| org.quantumbadger.redreader_117 | 3 | 3 | 2 | 2 | 0 | 0 | 2 |  |  |  |
| app.michaelwuensch.bitbanana_79 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.password.monitor_102 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.vrem.wifianalyzer_71 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| github.paroj.dsub2000_217 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| org.fedorahosted.freeotp_48 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.gelakinetic.mtgfam_99 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| io.treehouses.remote_6098 | 2 | 2 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| de.lukasneugebauer.nextcloudcookbook_62 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.craxiom.networksurvey_114 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |  |  |  |
| com.leekleak.trafficlight_38 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| com.sapuseven.untis_29198884 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.schwegelbin.openbible_46 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| de.stephanlindauer.criticalmaps_104 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| eu.faircode.email_2322 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |  |  |  |
| me.diamondforge.tokn_19 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| net.gaast.giggity_769 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| systems.sieber.droid_scep_7 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| com.ivanovsky.passnotes_11700 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.nononsenseapps.feeder.play_4025 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| rocks.poopjournal.metadataremover_20020 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.beemdevelopment.aegis_81 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 14 | 4 | 8 | 2 |

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 10 | 3 | 5 | 2 |
| severe-constant | 2 | 1 | 1 | 0 |
| undecided | 2 | 0 | 2 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 4 | 1 | 3 | 0 |
| sequence | 3 | 0 | 3 | 0 |
| violation | 7 | 3 | 2 | 2 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 34 | 34 | 0 | 1.0 | 0.6 | 0.0 | 0.7 |
