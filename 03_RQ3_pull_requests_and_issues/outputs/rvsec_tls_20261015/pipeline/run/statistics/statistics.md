# Estatísticas — run

Findings: 2. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 2 em **2 apps** (1 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SSLContextSpec | 2 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 100.0% | 34.2%–100.0% |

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
| not_established | 1 |
| confirmed | 1 |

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
| SSLContextSpec | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.exclude0122.xivpn.debug_484 | <clinit> | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +117/-1 | Use TLSv1.2 for Utils SSLContext initialization |  |
| network.loki.messenger.fdroid.debug_4545 | createRegularNodeOkHttpClient | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success_app_module_only | sim | 2 | +111/-1 | Use TLSv1.2 for Regular Node HTTP clients |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 correção proposta: 2 de 2 apps, ≥1 PR pronto: 2 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.exclude0122.xivpn.debug_484 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |
| network.loki.messenger.fdroid.debug_4545 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 2 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| io.github.exclude0122.xivpn.debug_484.apk | :app:testArm64_v8aDebugUnitTest | success | – | sucesso |
| network.loki.messenger.fdroid.debug_4545.apk | :app:compileFdroidDebugSources | success_app_module_only | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 2 | 21 | 0 | 0.2 | 0.6 | 1.1 | 1.8 |
