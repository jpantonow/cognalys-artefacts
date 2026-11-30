# Estatísticas — run_v2

Findings: 5. Execuções lidas: run_v2.

## 1. Visão geral

- **Findings:** 5 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 5, mediana 5, máximo 5.
- **Label do monitor:** sequence 3 (60.0%), violation 1 (20.0%), platform-default 1 (20.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SSLContextSpec | 2 | 40.0% |
| KeyStoreSpec | 2 | 40.0% |
| TrustManagerFactorySpec | 1 | 20.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 4 | 80.0% | 37.6%–96.4% |
| correção não aplicável: código mudou upstream | 1 | 20.0% | 3.6%–62.4% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| correção não aplicável: código mudou upstream | o branch de destino já não tem a violação | 1 |

### Desfecho × label do monitor

| desfecho | platform-default | sequence | violation | total |
|---|---|---|---|---|
| PR pronto | 1 | 3 | 0 | 4 |
| correção não aplicável: código mudou upstream | 0 | 0 | 1 | 1 |
| **total** | 1 | 3 | 1 | 5 |

### Desfecho × especificação

| desfecho | KeyStoreSpec | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|
| PR pronto | 2 | 1 | 1 | 4 |
| correção não aplicável: código mudou upstream | 0 | 1 | 0 | 1 |
| **total** | 2 | 2 | 1 | 5 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 5 | 100.0% | 56.6%–100.0% |
| analisado pelo LLM | 5 | 100.0% | 56.6%–100.0% |
| violação confirmada | 5 | 100.0% | 56.6%–100.0% |
| correção proposta | 5 | 100.0% | 56.6%–100.0% |
| solução gerada | 5 | 100.0% | 56.6%–100.0% |
| aplicada na worktree | 4 | 80.0% | 37.6%–96.4% |
| build ok | 4 | 80.0% | 37.6%–96.4% |
| PR pronto (commit) | 4 | 80.0% | 37.6%–96.4% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 5 |

### Funil por label do monitor

| etapa | platform-default (n=1) | sequence (n=3) | violation (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 3 (100.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 3 (100.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 3 (100.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | KeyStoreSpec (n=2) | SSLContextSpec (n=2) | TrustManagerFactorySpec (n=1) |
|---|---|---|---|
| importado | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| correção proposta | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| solução gerada | 2 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) |
| build ok | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) |
| PR pronto (commit) | 2 (100.0%) | 1 (50.0%) | 1 (100.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 4 | 0 | 0 | 4 |
| FIX_SUPPORTED | 1 | 0 | 0 | 1 |
| **total** | 5 | 0 | 0 | 5 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 3 |
| non_security | 1 |
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 5 | 0 | 5 |
| **total** | 5 | 0 | 5 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 5 | 0 | 0 | 5 |
| **total** | 5 | 0 | 0 | 5 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyStoreSpec | 2 | 0 | 0 | 2 |
| SSLContextSpec | 2 | 0 | 0 | 2 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 5 | 0 | 0 | 5 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64 | insertConscrypt | SSLContextSpec | FIX_SUPPORTED | NOT_APPLICABLE_TO_BASE | – | não | – | – |  |  |
| xyz.zedler.patrick.grocy.debug_64 | <init> | SSLContextSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +0/-1 | Initialize the TLS SSLContext only once |  |
| xyz.zedler.patrick.grocy.debug_64 | save | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +0/-4 | Avoid saving empty BKS keystores during load |  |
| xyz.zedler.patrick.grocy.debug_64 | load | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +0/-6 | Remove preliminary KeyStore load before file loading |  |
| xyz.zedler.patrick.grocy.debug_64 | getTrustManager | TrustManagerFactorySpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +13/-2 | Load Android system CAs for the default trust manager |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64 | 5 | 5 | 5 | 5 | 5 | 4 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| platform-default | 1 | 1 | 0 | 0 |
| sequence | 3 | 3 | 0 | 0 |
| violation | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyStoreSpec | 2 | 2 | 0 | 0 |
| SSLContextSpec | 2 | 2 | 0 | 0 |
| TrustManagerFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 4 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| xyz.zedler.patrick.grocy.debug_64.apk | assembleDebug | success | – | sucesso |
| xyz.zedler.patrick.grocy.debug_64.apk | assembleDebug | success | – | sucesso |
| xyz.zedler.patrick.grocy.debug_64.apk | assembleDebug | success | – | sucesso |
| xyz.zedler.patrick.grocy.debug_64.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v2 | 5 | 30 | 0 | 0.2 | 0.5 | 0.5 | 1.1 |
