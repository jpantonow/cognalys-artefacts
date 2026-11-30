# Estatísticas — run

Findings: 3. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Label do monitor:** platform-default 2 (66.7%), application-manager 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| TrustManagerFactorySpec | 1 | 33.3% |
| KeyManagerFactorySpec | 1 | 33.3% |
| SSLContextSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 33.3% | 6.1%–79.2% |
| violação sem impacto de segurança | 2 | 66.7% | 20.8%–93.9% |

Dos 1 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 1 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | TrustManagerFactory.init(KeyStore) documents null as requesting the default trust material. The code uses that documented path. An explicitly constructed store can bypass platform configuration, while passing a null default argument to another governed API would only move the finding. [C1, C4; https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html] | 1 |
| violação sem impacto de segurança | analisado junto com invokeSuspend, sem efeito no patch; SSLContext.init still receives the same application-defined SyncTrustManager, not a factory-produced manager. | 1 |

### Desfecho × label do monitor

| desfecho | application-manager | platform-default | total |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 2 |
| PR pronto | 0 | 1 | 1 |
| **total** | 1 | 2 | 3 |

### Desfecho × especificação

| desfecho | KeyManagerFactorySpec | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 0 | 1 | 1 | 2 |
| PR pronto | 1 | 0 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 2 | 66.7% | 20.8%–93.9% |
| solução gerada | 1 | 33.3% | 6.1%–79.2% |
| aplicada na worktree | 1 | 33.3% | 6.1%–79.2% |
| build ok | 1 | 33.3% | 6.1%–79.2% |
| PR pronto (commit) | 1 | 33.3% | 6.1%–79.2% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (revisão) | 1 | 33.3% | 6.1%–79.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |
| sem registro | 1 |

### Funil por label do monitor

| etapa | application-manager (n=1) | platform-default (n=2) |
|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 1 (100.0%) | 2 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (50.0%) |
| solução gerada | 0 (0.0%) | 1 (50.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (50.0%) |
| build ok | 0 (0.0%) | 1 (50.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (50.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 1 (50.0%) |

### Funil por especificação

| etapa | KeyManagerFactorySpec (n=1) | SSLContextSpec (n=1) | TrustManagerFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| NO_SAFE_FIX | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| non_security | 1 |
| not_established | 1 |
| (vazio) | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 2 | 0 | 2 |
| sem registro | 1 | 0 | 1 |
| **total** | 3 | 0 | 3 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 2 | 0 | 0 | 2 |
| sem registro | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyManagerFactorySpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| eu.fliegendewurst.triliumdroid.debug_24 | invokeSuspend | KeyManagerFactorySpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +0/-5 | Remove the unused key manager factory initialization |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| eu.fliegendewurst.triliumdroid.debug_24 | 3 | 3 | 3 | 3 | 2 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| platform-default | 2 | 2 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyManagerFactorySpec | 1 | 1 | 0 | 0 |
| SSLContextSpec | 1 | 1 | 0 | 0 |
| TrustManagerFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| eu.fliegendewurst.triliumdroid.debug_24.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 2 | 15 | 0 | 0.1 | 0.2 | 0.0 | 0.3 |
