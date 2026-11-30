# Estatísticas — run9

Findings: 3. Execuções lidas: run9.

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
| PR pronto | 3 | 100.0% | 43.8%–100.0% |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 3 | 100.0% | 43.8%–100.0% |
| aplicada na worktree | 3 | 100.0% | 43.8%–100.0% |
| build ok | 3 | 100.0% | 43.8%–100.0% |
| PR pronto (commit) | 3 | 100.0% | 43.8%–100.0% |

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
| SAFE_INTERNAL_DIGEST_MIGRATION | 2 | 0 | 0 | 2 |
| FIX_SUPPORTED | 1 | 0 | 0 | 1 |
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
| MessageDigestSpec | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.woheller69.whobird.debug_54 | checkModels | MessageDigestSpec | FIX_SUPPORTED | SUCCESS | success | sim | 1 | +20/-21 | Switch downloader integrity checks to SHA-256 |  |
| org.woheller69.whobird.debug_54 | lambda$downloadModels$10 | MessageDigestSpec | SAFE_INTERNAL_DIGEST_MIGRATION | SUCCESS | success | sim | 1 | +20/-21 | Use SHA-256 for downloaded model validation |  |
| org.woheller69.whobird.debug_54 | lambda$downloadModels$4 | MessageDigestSpec | SAFE_INTERNAL_DIGEST_MIGRATION | SUCCESS | success | sim | 1 | +20/-21 | Verify downloaded models with SHA-256 |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.woheller69.whobird.debug_54 | 3 | 3 | 3 | 3 | 3 | 3 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 3 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.woheller69.whobird.debug_54.apk | assembleDebug | success | – | sucesso |
| org.woheller69.whobird.debug_54.apk | assembleDebug | success | – | sucesso |
| org.woheller69.whobird.debug_54.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run9 | 3 | 19 | 0 | 0.1 | 0.2 | 0.4 | 0.6 |
