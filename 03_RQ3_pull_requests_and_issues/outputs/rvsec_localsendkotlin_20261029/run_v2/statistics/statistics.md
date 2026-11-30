# Estatísticas — run_v2

Findings: 3. Execuções lidas: run_v2.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Label do monitor:** creation-unobserved 1 (33.3%), sequence 1 (33.3%), application-manager 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyPairSpec | 1 | 33.3% |
| KeyStoreSpec | 1 | 33.3% |
| SSLContextSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| issue para o mantenedor do app | 1 | 33.3% | 6.1%–79.2% |
| violação sem impacto de segurança | 2 | 66.7% | 20.8%–93.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | Every proposed change leaves the calls the checker observes as they were: The runtime checker still observes the same `KeyPairGenerator.initialize`, `generateKeyPair`, `KeyPair.getPrivate`, `KeyPair.getPublic`, certificate creation, and `KeyStore.setKeyEntry` calls with the same objects and values. Kotlin property syntax and its Java getter invocation are the same call for this purpose. | 1 |
| violação sem impacto de segurança | resolvido junto com loadOrCreateKeyStore; Every proposed change leaves the calls the checker observes as they were: The runtime checker still observes the same `KeyPairGenerator.initialize`, `generateKeyPair`, `KeyPair.getPrivate`, `KeyPair.getPublic`, certificate creation, and `KeyStore.setKeyEntry` calls with the same objects and values. Kotlin property syntax and its Java getter invocation are the same call for this purpose. | 1 |
| issue para o mantenedor do app | mouse233/localsend-kotlin | 1 |

### Desfecho × label do monitor

| desfecho | application-manager | creation-unobserved | sequence | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 0 | 1 | 1 | 2 |
| issue para o mantenedor do app | 1 | 0 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

### Desfecho × especificação

| desfecho | KeyPairSpec | KeyStoreSpec | SSLContextSpec | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 0 | 2 |
| issue para o mantenedor do app | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 0 | 0.0% | 0.0%–56.2% |
| aplicada na worktree | 0 | 0.0% | 0.0%–56.2% |
| build ok | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–56.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por label do monitor

| etapa | application-manager (n=1) | creation-unobserved (n=1) | sequence (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | KeyPairSpec (n=1) | KeyStoreSpec (n=1) | SSLContextSpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| unknown | 2 |
| confirmed | 1 |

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
| KeyPairSpec | 1 | 0 | 0 | 1 |
| KeyStoreSpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| io.github.mouse233.localsendkotlin.debug_23 | createSslContext | SSLContextSpec | app | mouse233/localsend-kotlin | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.mouse233.localsendkotlin.debug_23 | 3 | 3 | 3 | 3 | 3 | 0 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| application-manager | 1 | 1 | 0 | 0 |
| creation-unobserved | 1 | 1 | 0 | 0 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyPairSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 1 | 1 | 0 | 0 |
| SSLContextSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v2 | 2 | 22 | 0 | 0.3 | 0.3 | 0.0 | 0.3 |
