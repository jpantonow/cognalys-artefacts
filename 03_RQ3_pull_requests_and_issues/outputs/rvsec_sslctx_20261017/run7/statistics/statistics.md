# Estatísticas — run7

Findings: 2. Execuções lidas: run7.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (2 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.
- **Origem do código:** app 1 (50.0%), library 1 (50.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SSLContextSpec | 1 | 50.0% |
| MessageDigestSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 50.0% | 9.5%–90.5% |
| evidência insuficiente | 1 | 50.0% | 9.5%–90.5% |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| PR pronto | 1 | 0 | 1 |
| evidência insuficiente | 0 | 1 | 1 |
| **total** | 1 | 1 | 2 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | SSLContextSpec | total |
|---|---|---|---|
| PR pronto | 0 | 1 | 1 |
| evidência insuficiente | 1 | 0 | 1 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 1 | 50.0% | 9.5%–90.5% |
| correção proposta | 1 | 50.0% | 9.5%–90.5% |
| solução gerada | 1 | 50.0% | 9.5%–90.5% |
| aplicada na worktree | 1 | 50.0% | 9.5%–90.5% |
| build ok | 1 | 50.0% | 9.5%–90.5% |
| PR pronto (commit) | 1 | 50.0% | 9.5%–90.5% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 1 |
| external_dependency_candidate | 1 |

### Funil por origem

| etapa | app (n=1) | library (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 0 (0.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | SSLContextSpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 0 (0.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (100.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| NO_SAFE_FIX | 0 | 0 | 1 | 1 |
| **total** | 1 | 0 | 1 | 2 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| confirmed | 1 |
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| bytecode (cache do Gradle) | 1 | 0 | 1 |
| código-fonte | 1 | 0 | 1 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| bytecode (cache do Gradle) | 0 | 0 | 1 | 1 |
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 1 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 0 | 0 | 1 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 1 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.zfdang.zsmth_android.debug_1031 | getUnsafeOkHttpClient | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +113/-30 | Use TLS and validate certificates in the OkHttp client |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.zfdang.zsmth_android.debug_1031 | 2 | 1 | 2 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 1 | 1 | 0 | 0 |
| library | 1 | 0 | 0 | 1 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.zfdang.zsmth_android.debug_1031.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run7 | 2 | 5 | 0 | 0.0 | 0.1 | 0.1 | 0.2 |
