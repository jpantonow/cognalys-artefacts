# Estatísticas — rerun

Findings: 3. Execuções lidas: rerun.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Origem do código:** library 2 (66.7%), app 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| TrustManagerFactorySpec | 1 | 33.3% |
| SSLContextSpec | 1 | 33.3% |
| MessageDigestSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 33.3% | 6.1%–79.2% |
| falso positivo reconhecido | 1 | 33.3% | 6.1%–79.2% |
| evidência insuficiente | 1 | 33.3% | 6.1%–79.2% |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| PR pronto | 1 | 0 | 1 |
| falso positivo reconhecido | 0 | 1 | 1 |
| evidência insuficiente | 0 | 1 | 1 |
| **total** | 1 | 2 | 3 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|
| PR pronto | 1 | 0 | 0 | 1 |
| falso positivo reconhecido | 0 | 1 | 0 | 1 |
| evidência insuficiente | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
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
| external_dependency_candidate | 2 |
| success | 1 |

### Funil por origem

| etapa | app (n=1) | library (n=2) |
|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 1 (100.0%) | 0 (0.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | SSLContextSpec (n=1) | TrustManagerFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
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
| NO_SAFE_FIX | 0 | 1 | 1 | 2 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 2 |
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| bytecode (cache do Gradle) | 2 | 0 | 2 |
| código-fonte | 1 | 0 | 1 |
| **total** | 3 | 0 | 3 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| bytecode (cache do Gradle) | 0 | 1 | 1 | 2 |
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 0 | 1 | 0 | 1 |
| TrustManagerFactorySpec | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| livio.rssreader.debug_120 | writeFile | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +27/-13 | Use versioned SHA-256 checksums for file records |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| livio.rssreader.debug_120 | 3 | 1 | 3 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 1 | 1 | 0 | 0 |
| library | 2 | 0 | 1 | 1 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| SSLContextSpec | 1 | 0 | 1 | 0 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| livio.rssreader.debug_120.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| rerun | 3 | 3 | 0 | 0.0 | 0.0 | 0.0 | 0.1 |
