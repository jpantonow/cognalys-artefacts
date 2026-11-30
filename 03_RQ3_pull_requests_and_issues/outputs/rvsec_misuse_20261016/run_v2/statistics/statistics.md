# Estatísticas — run_v2

Findings: 3. Execuções lidas: run_v2.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.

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
| PR pronto | 1 | 33.3% | 6.1%–79.2% |
| não analisado | 2 | 66.7% | 20.8%–93.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| não analisado | resolvido junto com getKeyFromPassphrase | 1 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | PBEKeySpecSpec | SecretKeyFactorySpec | total |
|---|---|---|---|---|
| não analisado | 0 | 1 | 1 | 2 |
| PR pronto | 1 | 0 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 1 | 33.3% | 6.1%–79.2% |
| violação confirmada | 1 | 33.3% | 6.1%–79.2% |
| correção proposta | 1 | 33.3% | 6.1%–79.2% |
| solução gerada | 1 | 33.3% | 6.1%–79.2% |
| aplicada na worktree | 1 | 33.3% | 6.1%–79.2% |
| build ok | 1 | 33.3% | 6.1%–79.2% |
| PR pronto (commit) | 1 | 33.3% | 6.1%–79.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | PBEKeySpecSpec (n=1) | SecretKeyFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| violação confirmada | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 1 | 2 | 3 |
| **total** | 1 | 2 | 3 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

### Motivos de não análise

| motivo | n |
|---|---|
| sem motivo registrado | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | <init> | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +2/-2 | Use SHA-256 for ConversationListAdapter digests |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | 3 | 3 | 1 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v2 | – | – | – | 0.0 | 0.2 | 0.0 | 0.3 |
