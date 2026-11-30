# Estatísticas — subset_issues

Findings: 2. Execuções lidas: subset_issues.

## 1. Visão geral

- **Findings:** 2 em **2 apps** (2 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.
- **Outcome do pacote:** severe-constant 1 (50.0%), severe-trust-all 1 (50.0%)
- **Label do monitor:** not-observed 1 (50.0%), application-manager 1 (50.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SecretKeySpecSpec | 1 | 50.0% |
| SSLContextSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| issue para o mantenedor do app | 2 | 100.0% | 34.2%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | AEFeinstein/mtg-familiar | 1 |
| issue para o mantenedor do app | paroj/DSub2000 | 1 |

### Desfecho × outcome do pacote

| desfecho | severe-constant | severe-trust-all | total |
|---|---|---|---|
| issue para o mantenedor do app | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

### Desfecho × label do monitor

| desfecho | application-manager | not-observed | total |
|---|---|---|---|
| issue para o mantenedor do app | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

### Desfecho × especificação

| desfecho | SSLContextSpec | SecretKeySpecSpec | total |
|---|---|---|---|
| issue para o mantenedor do app | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 2 | 100.0% | 34.2%–100.0% |
| correção proposta | 1 | 50.0% | 9.5%–90.5% |
| solução gerada | 0 | 0.0% | 0.0%–65.8% |
| aplicada na worktree | 0 | 0.0% | 0.0%–65.8% |
| build ok | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–65.8% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |

### Funil por outcome do pacote

| etapa | severe-constant (n=1) | severe-trust-all (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | application-manager (n=1) | not-observed (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | SSLContextSpec (n=1) | SecretKeySpecSpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 1 | 0 | 0 | 1 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| confirmed | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 2 | 0 | 2 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SecretKeySpecSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| com.gelakinetic.mtgfam_99 | fetch | SecretKeySpecSpec | app | AEFeinstein/mtg-familiar | no_safe_fix |
| github.paroj.dsub2000_217 | <init> | SSLContextSpec | app | paroj/DSub2000 | generation_blocked |

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 issue: 2 de 2 apps, ≥1 correção proposta: 1 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.gelakinetic.mtgfam_99 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |  |  |  |
| github.paroj.dsub2000_217 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| severe-constant | 1 | 1 | 0 | 0 |
| severe-trust-all | 1 | 1 | 0 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| not-observed | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| SSLContextSpec | 1 | 1 | 0 | 0 |
| SecretKeySpecSpec | 1 | 1 | 0 | 0 |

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
| subset_issues | 2 | 11 | 0 | 0.1 | 0.1 | 0.0 | 0.1 |
