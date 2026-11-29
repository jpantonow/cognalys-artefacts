# Estatísticas — subset_policy2

Findings: 3. Execuções lidas: subset_policy2.

## 1. Visão geral

- **Findings:** 3 em **2 apps** (3 especificações).
- **Findings por app:** mínimo 1, mediana 2, máximo 2.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| PBEKeySpecSpec | 1 | 33.3% |
| SecretKeyFactorySpec | 1 | 33.3% |
| MessageDigestSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| issue para o mantenedor do app | 3 | 100.0% | 43.8%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | michaelWuensch/BitBanana | 2 |
| issue para o mantenedor do app | chrismiceli/motp | 1 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | PBEKeySpecSpec | SecretKeyFactorySpec | total |
|---|---|---|---|---|
| issue para o mantenedor do app | 1 | 1 | 1 | 3 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 0 | 0.0% | 0.0%–56.2% |
| aplicada na worktree | 0 | 0.0% | 0.0%–56.2% |
| build ok | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–56.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | PBEKeySpecSpec (n=1) | SecretKeyFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| confirmed | 2 |
| not_established | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 3 | 0 | 3 |
| **total** | 3 | 0 | 3 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| PBEKeySpecSpec | 1 | 0 | 0 | 1 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| SecretKeyFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | PBEKeySpecSpec | app | michaelWuensch/BitBanana | generation_blocked |
| app.michaelwuensch.bitbanana_79 | encodePbkdf2 | SecretKeyFactorySpec | app | michaelWuensch/BitBanana | generation_blocked |
| org.cry.otp_31 | <init> | MessageDigestSpec | app | chrismiceli/motp | generation_blocked |

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 correção proposta: 2 de 2 apps, ≥1 issue: 2 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| app.michaelwuensch.bitbanana_79 | 2 | 2 | 2 | 2 | 2 | 0 | 2 |  |  |  |
| org.cry.otp_31 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| PBEKeySpecSpec | 1 | 1 | 0 | 0 |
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
| subset_policy2 | 3 | 34 | 0 | 0.3 | 0.3 | 0.0 | 0.3 |
