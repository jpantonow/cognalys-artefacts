# Estatísticas — subset_openai

Findings: 11. Execuções lidas: subset_openai.

## 1. Visão geral

- **Findings:** 11 em **9 apps** (7 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 2.
- **Outcome do pacote:** primary 8 (72.7%), severe-constant 3 (27.3%)
- **Label do monitor:** violation 5 (45.5%), sequence 3 (27.3%), not-observed 3 (27.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyStoreSpec | 3 | 27.3% |
| MessageDigestSpec | 2 | 18.2% |
| IvParameterSpecSpec | 2 | 18.2% |
| MacSpec | 1 | 9.1% |
| AlgorithmParametersSpec | 1 | 9.1% |
| KeyPairGeneratorSpec | 1 | 9.1% |
| SecretKeySpecSpec | 1 | 9.1% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 18.2% | 5.1%–47.7% |
| correção gerada, sem PR | 1 | 9.1% | 1.6%–37.7% |
| issue para o mantenedor do app | 4 | 36.4% | 15.2%–64.6% |
| falso positivo reconhecido | 1 | 9.1% | 1.6%–37.7% |
| evidência insuficiente | 2 | 18.2% | 5.1%–47.7% |
| não analisado | 1 | 9.1% | 1.6%–37.7% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | QuantumBadger/RedReader | 2 |
| não analisado | falha na chamada ao LLM (rede) | 1 |
| issue para o mantenedor do app | M66B/FairEmail | 1 |
| correção gerada, sem PR | build: failed (sem atribuição) | 1 |
| issue para o mantenedor do app | schorschii/Droid_SCEP | 1 |

### Desfecho × outcome do pacote

| desfecho | primary | severe-constant | total |
|---|---|---|---|
| issue para o mantenedor do app | 3 | 1 | 4 |
| PR pronto | 2 | 0 | 2 |
| evidência insuficiente | 0 | 2 | 2 |
| não analisado | 1 | 0 | 1 |
| correção gerada, sem PR | 1 | 0 | 1 |
| falso positivo reconhecido | 1 | 0 | 1 |
| **total** | 8 | 3 | 11 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | violation | total |
|---|---|---|---|---|
| issue para o mantenedor do app | 1 | 0 | 3 | 4 |
| PR pronto | 0 | 2 | 0 | 2 |
| evidência insuficiente | 2 | 0 | 0 | 2 |
| não analisado | 0 | 1 | 0 | 1 |
| correção gerada, sem PR | 0 | 0 | 1 | 1 |
| falso positivo reconhecido | 0 | 0 | 1 | 1 |
| **total** | 3 | 3 | 5 | 11 |

### Desfecho × especificação

| desfecho | AlgorithmParametersSpec | IvParameterSpecSpec | KeyPairGeneratorSpec | KeyStoreSpec | MacSpec | MessageDigestSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|---|---|
| issue para o mantenedor do app | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 4 |
| PR pronto | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| evidência insuficiente | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |
| não analisado | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| correção gerada, sem PR | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| falso positivo reconhecido | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **total** | 1 | 2 | 1 | 3 | 1 | 2 | 1 | 11 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 11 | 100.0% | 74.1%–100.0% |
| analisado pelo LLM | 10 | 90.9% | 62.3%–98.4% |
| violação confirmada | 7 | 63.6% | 35.4%–84.8% |
| correção proposta | 5 | 45.5% | 21.3%–72.0% |
| solução gerada | 3 | 27.3% | 9.7%–56.6% |
| aplicada na worktree | 3 | 27.3% | 9.7%–56.6% |
| build ok | 2 | 18.2% | 5.1%–47.7% |
| PR pronto (commit) | 2 | 18.2% | 5.1%–47.7% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 11 |

### Funil por outcome do pacote

| etapa | primary (n=8) | severe-constant (n=3) |
|---|---|---|
| importado | 8 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 7 (87.5%) | 3 (100.0%) |
| violação confirmada | 6 (75.0%) | 1 (33.3%) |
| correção proposta | 5 (62.5%) | 0 (0.0%) |
| solução gerada | 3 (37.5%) | 0 (0.0%) |
| aplicada na worktree | 3 (37.5%) | 0 (0.0%) |
| build ok | 2 (25.0%) | 0 (0.0%) |
| PR pronto (commit) | 2 (25.0%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | not-observed (n=3) | sequence (n=3) | violation (n=5) |
|---|---|---|---|
| importado | 3 (100.0%) | 3 (100.0%) | 5 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 2 (66.7%) | 5 (100.0%) |
| violação confirmada | 1 (33.3%) | 2 (66.7%) | 4 (80.0%) |
| correção proposta | 0 (0.0%) | 2 (66.7%) | 3 (60.0%) |
| solução gerada | 0 (0.0%) | 2 (66.7%) | 1 (20.0%) |
| aplicada na worktree | 0 (0.0%) | 2 (66.7%) | 1 (20.0%) |
| build ok | 0 (0.0%) | 2 (66.7%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 2 (66.7%) | 0 (0.0%) |

### Funil por especificação

| etapa | AlgorithmParametersSpec (n=1) | IvParameterSpecSpec (n=2) | KeyPairGeneratorSpec (n=1) | KeyStoreSpec (n=3) | MacSpec (n=1) | MessageDigestSpec (n=2) | SecretKeySpecSpec (n=1) |
|---|---|---|---|---|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) | 2 (66.7%) | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 0 (0.0%) | 1 (50.0%) | 1 (100.0%) | 2 (66.7%) | 1 (100.0%) | 2 (100.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 2 (66.7%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (66.7%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (66.7%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (66.7%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 2 (66.7%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 1 | 2 | 5 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 5 | 0 | 0 | 5 |
| **total** | 7 | 1 | 2 | 10 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 5 |
| non_security | 3 |
| unknown | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 10 | 1 | 11 |
| **total** | 10 | 1 | 11 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 7 | 1 | 2 | 10 |
| **total** | 7 | 1 | 2 | 10 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| IvParameterSpecSpec | 1 | 0 | 1 | 2 |
| KeyStoreSpec | 2 | 0 | 0 | 2 |
| MessageDigestSpec | 2 | 0 | 0 | 2 |
| SecretKeySpecSpec | 0 | 0 | 1 | 1 |
| MacSpec | 1 | 0 | 0 | 1 |
| AlgorithmParametersSpec | 0 | 1 | 0 | 1 |
| KeyPairGeneratorSpec | 1 | 0 | 0 | 1 |
| **total** | 7 | 1 | 2 | 10 |

### Motivos de não análise

| motivo | n |
|---|---|
| falha na chamada ao LLM (rede) | 1 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.leekleak.trafficlight_38 | getSecretKey | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +7/-1 | Call getKey after getEntry in CryptoManager |  |
| me.diamondforge.tokn_19 | getOrCreateKey | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +1/-1 | Retrieve Android keystore keys with getKey |  |
| org.cry.otp_31 | hmac_sha | MacSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 1 | +1/-0 | Document SHA-1 TOTP compatibility |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| eu.faircode.email_2322 | getFingerprint | MessageDigestSpec | app | M66B/FairEmail | no_safe_fix |
| org.quantumbadger.redreader_117 | sha1 | MessageDigestSpec | app | QuantumBadger/RedReader | generation_blocked |
| systems.sieber.droid_scep_7 | CertReq | KeyPairGeneratorSpec | app | schorschii/Droid_SCEP | generation_blocked |
| org.quantumbadger.redreader_117 | parseConfig | IvParameterSpecSpec | app | QuantumBadger/RedReader | no_safe_fix |

## 6. Apps

≥1 confirmado: 6 de 9 apps, ≥1 correção proposta: 5 de 9 apps, ≥1 issue: 3 de 9 apps, ≥1 PR pronto: 2 de 9 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.quantumbadger.redreader_117 | 2 | 2 | 2 | 2 | 1 | 0 | 2 |  |  |  |
| com.gelakinetic.mtgfam_99 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| com.craxiom.networksurvey_114 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  |  |  |
| com.leekleak.trafficlight_38 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |
| eu.faircode.email_2322 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| me.diamondforge.tokn_19 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |
| org.cry.otp_31 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| org.fedorahosted.freeotp_48 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |
| systems.sieber.droid_scep_7 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 7 | 6 | 1 | 0 |
| severe-constant | 3 | 1 | 0 | 2 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 3 | 1 | 0 | 2 |
| sequence | 2 | 2 | 0 | 0 |
| violation | 5 | 4 | 1 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| AlgorithmParametersSpec | 1 | 0 | 1 | 0 |
| IvParameterSpecSpec | 2 | 1 | 0 | 1 |
| KeyPairGeneratorSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 2 | 2 | 0 | 0 |
| MacSpec | 1 | 1 | 0 | 0 |
| MessageDigestSpec | 2 | 2 | 0 | 0 |
| SecretKeySpecSpec | 1 | 0 | 0 | 1 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 2 |
| não classificada | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.leekleak.trafficlight_38.apk | :app:assembleFullDebug | success | – | sucesso |
| me.diamondforge.tokn_19.apk | assembleDebug | success | – | sucesso |
| org.cry.otp_31.apk | assembleDebug | failed | – | não classificada |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| subset_openai | 11 | 67 | 1 | 0.7 | 1.4 | 0.4 | 1.9 |
