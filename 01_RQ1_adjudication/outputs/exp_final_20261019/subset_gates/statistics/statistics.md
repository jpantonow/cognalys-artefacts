# Estatísticas — subset_gates

Findings: 4. Execuções lidas: subset_gates.

## 1. Visão geral

- **Findings:** 4 em **3 apps** (4 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 2.
- **Outcome do pacote:** primary 3 (75.0%), severe-trust-all 1 (25.0%)
- **Label do monitor:** violation 3 (75.0%), application-manager 1 (25.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| PBEKeySpecSpec | 1 | 25.0% |
| SecretKeyFactorySpec | 1 | 25.0% |
| KeyPairGeneratorSpec | 1 | 25.0% |
| SSLContextSpec | 1 | 25.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| correção não aplicável: código mudou upstream | 1 | 25.0% | 4.6%–69.9% |
| issue para o mantenedor do app | 3 | 75.0% | 30.1%–95.4% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | michaelWuensch/BitBanana | 2 |
| issue para o mantenedor do app | schorschii/Droid_SCEP | 1 |
| correção não aplicável: código mudou upstream | ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH | 1 |

### Desfecho × outcome do pacote

| desfecho | primary | severe-trust-all | total |
|---|---|---|---|
| issue para o mantenedor do app | 3 | 0 | 3 |
| correção não aplicável: código mudou upstream | 0 | 1 | 1 |
| **total** | 3 | 1 | 4 |

### Desfecho × label do monitor

| desfecho | application-manager | violation | total |
|---|---|---|---|
| issue para o mantenedor do app | 0 | 3 | 3 |
| correção não aplicável: código mudou upstream | 1 | 0 | 1 |
| **total** | 1 | 3 | 4 |

### Desfecho × especificação

| desfecho | KeyPairGeneratorSpec | PBEKeySpecSpec | SSLContextSpec | SecretKeyFactorySpec | total |
|---|---|---|---|---|---|
| issue para o mantenedor do app | 1 | 1 | 0 | 1 | 3 |
| correção não aplicável: código mudou upstream | 0 | 0 | 1 | 0 | 1 |
| **total** | 1 | 1 | 1 | 1 | 4 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 4 | 100.0% | 51.0%–100.0% |
| analisado pelo LLM | 4 | 100.0% | 51.0%–100.0% |
| violação confirmada | 4 | 100.0% | 51.0%–100.0% |
| correção proposta | 4 | 100.0% | 51.0%–100.0% |
| solução gerada | 1 | 25.0% | 4.6%–69.9% |
| aplicada na worktree | 0 | 0.0% | 0.0%–49.0% |
| build ok | 0 | 0.0% | 0.0%–49.0% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–49.0% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 4 |

### Funil por outcome do pacote

| etapa | primary (n=3) | severe-trust-all (n=1) |
|---|---|---|
| importado | 3 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 1 (100.0%) |
| violação confirmada | 3 (100.0%) | 1 (100.0%) |
| correção proposta | 3 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | application-manager (n=1) | violation (n=3) |
|---|---|---|
| importado | 1 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 3 (100.0%) |
| violação confirmada | 1 (100.0%) | 3 (100.0%) |
| correção proposta | 1 (100.0%) | 3 (100.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | KeyPairGeneratorSpec (n=1) | PBEKeySpecSpec (n=1) | SSLContextSpec (n=1) | SecretKeyFactorySpec (n=1) |
|---|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 4 | 0 | 0 | 4 |
| **total** | 4 | 0 | 0 | 4 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| confirmed | 3 |
| non_security | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 4 | 0 | 4 |
| **total** | 4 | 0 | 4 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 4 | 0 | 0 | 4 |
| **total** | 4 | 0 | 0 | 4 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyPairGeneratorSpec | 1 | 0 | 0 | 1 |
| SecretKeyFactorySpec | 1 | 0 | 0 | 1 |
| PBEKeySpecSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| **total** | 4 | 0 | 0 | 4 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| github.paroj.dsub2000_217 | <init> | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | PBEKeySpecSpec | app | michaelWuensch/BitBanana | generation_blocked |
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | SecretKeyFactorySpec | app | michaelWuensch/BitBanana | generation_blocked |
| systems.sieber.droid_scep_7 | CertReq | KeyPairGeneratorSpec | app | schorschii/Droid_SCEP | generation_blocked |

## 6. Apps

≥1 confirmado: 3 de 3 apps, ≥1 correção proposta: 3 de 3 apps, ≥1 issue: 2 de 3 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| app.michaelwuensch.bitbanana_79 | 2 | 2 | 2 | 2 | 2 | 0 | 2 |  |  |  |
| systems.sieber.droid_scep_7 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |  |  |  |
| github.paroj.dsub2000_217 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 3 | 3 | 0 | 0 |
| severe-trust-all | 1 | 1 | 0 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| violation | 3 | 3 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyPairGeneratorSpec | 1 | 1 | 0 | 0 |
| PBEKeySpecSpec | 1 | 1 | 0 | 0 |
| SSLContextSpec | 1 | 1 | 0 | 0 |
| SecretKeyFactorySpec | 1 | 1 | 0 | 0 |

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
| subset_gates | 4 | 27 | 0 | 0.3 | 0.5 | 0.0 | 0.5 |
