# Estatísticas — subset_revisao_lacunas

Findings: 8. Execuções lidas: subset_revisao_lacunas.

## 1. Visão geral

- **Findings:** 8 em **6 apps** (5 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 2.
- **Outcome do pacote:** severe-constant 4 (50.0%), primary 3 (37.5%), severe-trust-all 1 (12.5%)
- **Label do monitor:** not-observed 4 (50.0%), violation 3 (37.5%), application-manager 1 (12.5%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| IvParameterSpecSpec | 2 | 25.0% |
| SecretKeySpecSpec | 2 | 25.0% |
| MessageDigestSpec | 2 | 25.0% |
| SSLContextSpec | 1 | 12.5% |
| CipherSpec | 1 | 12.5% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 5 | 62.5% | 30.6%–86.3% |
| correção gerada, sem PR | 1 | 12.5% | 2.2%–47.1% |
| issue para o mantenedor do app | 2 | 25.0% | 7.1%–59.1% |

Os 5 PRs prontos tocam 4 métodos distintos: findings de specs diferentes no mesmo método geram patches que se sobrepõem e devem ser revisados juntos.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | AEFeinstein/mtg-familiar | 1 |
| issue para o mantenedor do app | VREMSoftwareDevelopment/WifiAnalyzer | 1 |
| correção gerada, sem PR | build: failed (verified_preexisting_build_failure) | 1 |

### Desfecho × outcome do pacote

| desfecho | primary | severe-constant | severe-trust-all | total |
|---|---|---|---|---|
| PR pronto | 1 | 3 | 1 | 5 |
| issue para o mantenedor do app | 1 | 1 | 0 | 2 |
| correção gerada, sem PR | 1 | 0 | 0 | 1 |
| **total** | 3 | 4 | 1 | 8 |

### Desfecho × label do monitor

| desfecho | application-manager | not-observed | violation | total |
|---|---|---|---|---|
| PR pronto | 1 | 3 | 1 | 5 |
| issue para o mantenedor do app | 0 | 1 | 1 | 2 |
| correção gerada, sem PR | 0 | 0 | 1 | 1 |
| **total** | 1 | 4 | 3 | 8 |

### Desfecho × especificação

| desfecho | CipherSpec | IvParameterSpecSpec | MessageDigestSpec | SSLContextSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|
| PR pronto | 1 | 2 | 0 | 1 | 1 | 5 |
| issue para o mantenedor do app | 0 | 0 | 1 | 0 | 1 | 2 |
| correção gerada, sem PR | 0 | 0 | 1 | 0 | 0 | 1 |
| **total** | 1 | 2 | 2 | 1 | 2 | 8 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 8 | 100.0% | 67.6%–100.0% |
| analisado pelo LLM | 8 | 100.0% | 67.6%–100.0% |
| violação confirmada | 8 | 100.0% | 67.6%–100.0% |
| correção proposta | 7 | 87.5% | 52.9%–97.8% |
| solução gerada | 6 | 75.0% | 40.9%–92.9% |
| aplicada na worktree | 6 | 75.0% | 40.9%–92.9% |
| build ok | 5 | 62.5% | 30.6%–86.3% |
| PR pronto (commit) | 5 | 62.5% | 30.6%–86.3% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 8 |

### Funil por outcome do pacote

| etapa | primary (n=3) | severe-constant (n=4) | severe-trust-all (n=1) |
|---|---|---|---|
| importado | 3 (100.0%) | 4 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 4 (100.0%) | 1 (100.0%) |
| violação confirmada | 3 (100.0%) | 4 (100.0%) | 1 (100.0%) |
| correção proposta | 2 (66.7%) | 4 (100.0%) | 1 (100.0%) |
| solução gerada | 2 (66.7%) | 3 (75.0%) | 1 (100.0%) |
| aplicada na worktree | 2 (66.7%) | 3 (75.0%) | 1 (100.0%) |
| build ok | 1 (33.3%) | 3 (75.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (33.3%) | 3 (75.0%) | 1 (100.0%) |

### Funil por label do monitor

| etapa | application-manager (n=1) | not-observed (n=4) | violation (n=3) |
|---|---|---|---|
| importado | 1 (100.0%) | 4 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 4 (100.0%) | 3 (100.0%) |
| violação confirmada | 1 (100.0%) | 4 (100.0%) | 3 (100.0%) |
| correção proposta | 1 (100.0%) | 4 (100.0%) | 2 (66.7%) |
| solução gerada | 1 (100.0%) | 3 (75.0%) | 2 (66.7%) |
| aplicada na worktree | 1 (100.0%) | 3 (75.0%) | 2 (66.7%) |
| build ok | 1 (100.0%) | 3 (75.0%) | 1 (33.3%) |
| PR pronto (commit) | 1 (100.0%) | 3 (75.0%) | 1 (33.3%) |

### Funil por especificação

| etapa | CipherSpec (n=1) | IvParameterSpecSpec (n=2) | MessageDigestSpec (n=2) | SSLContextSpec (n=1) | SecretKeySpecSpec (n=2) |
|---|---|---|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| correção proposta | 1 (100.0%) | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) | 2 (100.0%) |
| solução gerada | 1 (100.0%) | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) | 1 (50.0%) |
| aplicada na worktree | 1 (100.0%) | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) | 1 (50.0%) |
| build ok | 1 (100.0%) | 2 (100.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) |
| PR pronto (commit) | 1 (100.0%) | 2 (100.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 7 | 0 | 0 | 7 |
| NO_SAFE_FIX | 1 | 0 | 0 | 1 |
| **total** | 8 | 0 | 0 | 8 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 4 |
| confirmed | 2 |
| non_security | 1 |
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 8 | 0 | 8 |
| **total** | 8 | 0 | 8 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 8 | 0 | 0 | 8 |
| **total** | 8 | 0 | 0 | 8 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| IvParameterSpecSpec | 2 | 0 | 0 | 2 |
| SecretKeySpecSpec | 2 | 0 | 0 | 2 |
| MessageDigestSpec | 2 | 0 | 0 | 2 |
| CipherSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| **total** | 8 | 0 | 0 | 8 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.gelakinetic.mtgfam_99 | fetch | IvParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +95/-0 | Validate CBC IV length before decryption |  |
| eu.faircode.email_2322 | getFingerprint | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 1 | +2/-1 | Use the canonical SHA-1 name for certificate fingerprints |  |
| github.paroj.dsub2000_217 | <init> | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +17/-34 | Use platform trust managers for HTTPS connections |  |
| org.fedorahosted.freeotp_48 | encrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +26/-0 | Add SecretKeyFactory key round-trip coverage |  |
| org.quantumbadger.redreader_117 | parseConfig | IvParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +141/-3 | Read IVs from versioned configuration records |  |
| org.quantumbadger.redreader_117 | parseConfig | SecretKeySpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +37/-1 | Route AES key bytes through SecretKey encoding |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| com.gelakinetic.mtgfam_99 | fetch | SecretKeySpecSpec | app | AEFeinstein/mtg-familiar | generation_blocked |
| com.vrem.wifianalyzer_71 | calculateGraphType | MessageDigestSpec | app | VREMSoftwareDevelopment/WifiAnalyzer | no_safe_fix |

## 6. Apps

≥1 confirmado: 6 de 6 apps, ≥1 correção proposta: 5 de 6 apps, ≥1 PR pronto: 4 de 6 apps, ≥1 issue: 2 de 6 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.gelakinetic.mtgfam_99 | 2 | 2 | 2 | 2 | 2 | 1 | 1 |  |  |  |
| org.quantumbadger.redreader_117 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |  |  |  |
| com.vrem.wifianalyzer_71 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| eu.faircode.email_2322 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |
| github.paroj.dsub2000_217 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |
| org.fedorahosted.freeotp_48 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 3 | 3 | 0 | 0 |
| severe-constant | 4 | 4 | 0 | 0 |
| severe-trust-all | 1 | 1 | 0 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| not-observed | 4 | 4 | 0 | 0 |
| violation | 3 | 3 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| IvParameterSpecSpec | 2 | 2 | 0 | 0 |
| MessageDigestSpec | 2 | 2 | 0 | 0 |
| SSLContextSpec | 1 | 1 | 0 | 0 |
| SecretKeySpecSpec | 2 | 2 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 5 |
| falha pré-existente na base | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.fedorahosted.freeotp_48.apk | :mobile:assembleDebugAndroidTest | success | – | sucesso |
| org.quantumbadger.redreader_117.apk | testDebugUnitTest | success | – | sucesso |
| com.gelakinetic.mtgfam_99.apk | :mobile:assembleDebugAndroidTest | success | – | sucesso |
| eu.faircode.email_2322.apk | :app:assembleAmazon | failed | verified_preexisting_build_failure | falha pré-existente na base |
| github.paroj.dsub2000_217.apk | :app:assembleFlossDebug | success | – | sucesso |
| org.quantumbadger.redreader_117.apk | testDebugUnitTest | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| subset_revisao_lacunas | 8 | 66 | 0 | 0.6 | 0.7 | 0.3 | 1.0 |
