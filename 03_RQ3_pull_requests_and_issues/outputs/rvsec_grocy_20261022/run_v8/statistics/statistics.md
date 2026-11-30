# Estatísticas — run_v8

Findings: 2. Execuções lidas: run_v8.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (1 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyStoreSpec | 2 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 100.0% | 34.2%–100.0% |

Dos 2 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 2 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| PR pronto | resolvido junto com load | 1 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 2 | 100.0% | 34.2%–100.0% |
| correção proposta | 2 | 100.0% | 34.2%–100.0% |
| solução gerada | 2 | 100.0% | 34.2%–100.0% |
| aplicada na worktree | 2 | 100.0% | 34.2%–100.0% |
| build ok | 2 | 100.0% | 34.2%–100.0% |
| PR pronto (commit) | 2 | 100.0% | 34.2%–100.0% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (revisão) | 2 | 100.0% | 34.2%–100.0% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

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
| código-fonte | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyStoreSpec | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64 | save | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +14/-11 | Separate keystore initialization from file loading |  |
| xyz.zedler.patrick.grocy.debug_64 | load | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +14/-11 | Separate keystore initialization from file loading |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64 | 2 | 2 | 2 | 2 | 2 | 2 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v8 | 1 | 13 | 0 | 0.1 | 0.2 | 0.1 | 0.3 |
