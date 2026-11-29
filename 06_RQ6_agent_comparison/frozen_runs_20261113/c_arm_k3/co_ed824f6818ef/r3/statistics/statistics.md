# Estatísticas — r3

Findings: 2. Execuções lidas: r3.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (2 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| IvParameterSpecSpec | 1 | 50.0% |
| SecretKeySpecSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| evidência insuficiente | 2 | 100.0% | 34.2%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| evidência insuficiente | analisado junto com encrypt | 1 |

### Desfecho × especificação

| desfecho | IvParameterSpecSpec | SecretKeySpecSpec | total |
|---|---|---|---|
| evidência insuficiente | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 0 | 0.0% | 0.0%–65.8% |
| correção proposta | 0 | 0.0% | 0.0%–65.8% |
| solução gerada | 0 | 0.0% | 0.0%–65.8% |
| aplicada na worktree | 0 | 0.0% | 0.0%–65.8% |
| build ok | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–65.8% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |

### Funil por especificação

| etapa | IvParameterSpecSpec (n=1) | SecretKeySpecSpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 0 (0.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 0 | 0 | 2 | 2 |
| **total** | 0 | 0 | 2 | 2 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 2 | 0 | 2 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 0 | 0 | 2 | 2 |
| **total** | 0 | 0 | 2 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| IvParameterSpecSpec | 0 | 0 | 1 | 1 |
| SecretKeySpecSpec | 0 | 0 | 1 | 1 |
| **total** | 0 | 0 | 2 | 2 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps



| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.treehouses.remote_6098 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| IvParameterSpecSpec | 1 | 0 | 0 | 1 |
| SecretKeySpecSpec | 1 | 0 | 0 | 1 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|

## 10. Custo

| execução | findings | chamadas LLM | falhas | reaproveitadas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|---|
| r3 | 1 | 5 | 0 | 0 | 0.0 | 0.1 | 0.0 | 0.1 |
