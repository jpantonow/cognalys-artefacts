# Estatísticas — run5

Findings: 3. Execuções lidas: run5.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (1 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 3 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| correção gerada, sem PR | 1 | 33.3% | 6.1%–79.2% |
| issue para o mantenedor do app | 2 | 66.7% | 20.8%–93.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | woheller69/whoBIRD | 2 |
| correção gerada, sem PR | build: failed (sem atribuição) | 1 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 1 | 33.3% | 6.1%–79.2% |
| aplicada na worktree | 1 | 33.3% | 6.1%–79.2% |
| build ok | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–56.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SAFE_INTERNAL_DIGEST_MIGRATION | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| confirmed | 3 |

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
| MessageDigestSpec | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.woheller69.whobird.debug_54 | lambda$downloadModels$10 | MessageDigestSpec | SAFE_INTERNAL_DIGEST_MIGRATION | SUCCESS | failed | não | 0 | +1/-1 | Fix lambda$downloadModels$10 |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| org.woheller69.whobird.debug_54 | checkModels | MessageDigestSpec | app | woheller69/whoBIRD | generation_blocked |
| org.woheller69.whobird.debug_54 | lambda$downloadModels$4 | MessageDigestSpec | app | woheller69/whoBIRD | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.woheller69.whobird.debug_54 | 3 | 3 | 3 | 3 | 3 | 0 | 2 |  |  |  |

## 7. Decisão do pipeline × rótulos

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| não classificada | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.woheller69.whobird.debug_54.apk | assembleDebug | failed | – | não classificada |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run5 | 3 | 6 | 0 | 0.0 | 0.1 | 0.0 | 0.1 |
