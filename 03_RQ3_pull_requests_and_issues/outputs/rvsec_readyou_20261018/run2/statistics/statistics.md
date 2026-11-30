# Estatísticas — run2

Findings: 4. Execuções lidas: run2.

## 1. Visão geral

- **Findings:** 4 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 4, mediana 4, máximo 4.
- **Origem do código:** library 3 (75.0%), app 1 (25.0%)
- **Label do monitor:** platform-default 2 (50.0%), violation 1 (25.0%), application-manager 1 (25.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SSLContextSpec | 2 | 50.0% |
| TrustManagerFactorySpec | 1 | 25.0% |
| MessageDigestSpec | 1 | 25.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 25.0% | 4.6%–69.9% |
| issue para a biblioteca | 2 | 50.0% | 15.0%–85.0% |
| falso positivo reconhecido | 1 | 25.0% | 4.6%–69.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para a biblioteca | square/okhttp | 1 |
| issue para a biblioteca | square/okio | 1 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| issue para a biblioteca | 0 | 2 | 2 |
| PR pronto | 1 | 0 | 1 |
| falso positivo reconhecido | 0 | 1 | 1 |
| **total** | 1 | 3 | 4 |

### Desfecho × label do monitor

| desfecho | application-manager | platform-default | violation | total |
|---|---|---|---|---|
| issue para a biblioteca | 0 | 1 | 1 | 2 |
| PR pronto | 1 | 0 | 0 | 1 |
| falso positivo reconhecido | 0 | 1 | 0 | 1 |
| **total** | 1 | 2 | 1 | 4 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|
| issue para a biblioteca | 1 | 0 | 1 | 2 |
| PR pronto | 0 | 1 | 0 | 1 |
| falso positivo reconhecido | 0 | 1 | 0 | 1 |
| **total** | 1 | 2 | 1 | 4 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 4 | 100.0% | 51.0%–100.0% |
| analisado pelo LLM | 4 | 100.0% | 51.0%–100.0% |
| violação confirmada | 3 | 75.0% | 30.1%–95.4% |
| correção proposta | 1 | 25.0% | 4.6%–69.9% |
| solução gerada | 1 | 25.0% | 4.6%–69.9% |
| aplicada na worktree | 1 | 25.0% | 4.6%–69.9% |
| build ok | 1 | 25.0% | 4.6%–69.9% |
| PR pronto (commit) | 1 | 25.0% | 4.6%–69.9% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| external_dependency_candidate | 3 |
| success | 1 |

### Funil por origem

| etapa | app (n=1) | library (n=3) |
|---|---|---|
| importado | 1 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 3 (100.0%) |
| violação confirmada | 1 (100.0%) | 2 (66.7%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | application-manager (n=1) | platform-default (n=2) | violation (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (50.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | SSLContextSpec (n=2) | TrustManagerFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (50.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 1 | 0 | 3 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 3 | 1 | 0 | 4 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 2 |
| unknown | 1 |
| confirmed | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| bytecode (cache do Gradle) | 3 | 0 | 3 |
| código-fonte | 1 | 0 | 1 |
| **total** | 4 | 0 | 4 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| bytecode (cache do Gradle) | 2 | 1 | 0 | 3 |
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 3 | 1 | 0 | 4 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SSLContextSpec | 1 | 1 | 0 | 2 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 1 | 0 | 4 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| me.ash.reader.debug_47 | setupSsl | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 3 | +16/-17 | Restore platform TLS certificate and hostname validation |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| me.ash.reader.debug_47 | platformTrustManager | TrustManagerFactorySpec | biblioteca | square/okhttp | no_safe_fix |
| me.ash.reader.debug_47 | digest$okio | MessageDigestSpec | biblioteca | square/okio | no_safe_fix |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| me.ash.reader.debug_47 | 4 | 1 | 4 | 3 | 1 | 1 | 2 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 1 | 1 | 0 | 0 |
| library | 3 | 2 | 1 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| platform-default | 2 | 1 | 1 | 0 |
| violation | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| SSLContextSpec | 2 | 1 | 1 | 0 |
| TrustManagerFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| me.ash.reader.debug_47.apk | :app:assembleFdroidDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run2 | 4 | 8 | 0 | 0.1 | 0.2 | 0.3 | 0.6 |
