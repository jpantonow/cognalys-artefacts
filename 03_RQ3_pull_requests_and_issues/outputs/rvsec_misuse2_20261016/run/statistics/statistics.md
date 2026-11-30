# Estatísticas — run

Findings: 23. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 23 em **1 apps** (6 especificações).
- **Findings por app:** mínimo 23, mediana 23, máximo 23.
- **Origem do código:** library 17 (73.9%), app 6 (26.1%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| CipherSpec | 8 | 34.8% |
| IvChainJunctionSpec | 4 | 17.4% |
| SecretKeySpecSpec | 4 | 17.4% |
| GCMParameterSpecSpec | 3 | 13.0% |
| IvParameterSpecSpec | 2 | 8.7% |
| KeyStoreSpec | 2 | 8.7% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| issue para a biblioteca | 2 | 8.7% | 2.4%–26.8% |
| falso positivo reconhecido | 8 | 34.8% | 18.8%–55.1% |
| evidência insuficiente | 13 | 56.5% | 36.8%–74.4% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para a biblioteca | tink-crypto/tink-java | 2 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| evidência insuficiente | 5 | 8 | 13 |
| falso positivo reconhecido | 1 | 7 | 8 |
| issue para a biblioteca | 0 | 2 | 2 |
| **total** | 6 | 17 | 23 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | IvChainJunctionSpec | IvParameterSpecSpec | KeyStoreSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|---|
| evidência insuficiente | 3 | 3 | 1 | 0 | 2 | 4 | 13 |
| falso positivo reconhecido | 5 | 0 | 1 | 2 | 0 | 0 | 8 |
| issue para a biblioteca | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| **total** | 8 | 3 | 4 | 2 | 2 | 4 | 23 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 23 | 100.0% | 85.7%–100.0% |
| analisado pelo LLM | 23 | 100.0% | 85.7%–100.0% |
| violação confirmada | 2 | 8.7% | 2.4%–26.8% |
| correção proposta | 0 | 0.0% | 0.0%–14.3% |
| solução gerada | 0 | 0.0% | 0.0%–14.3% |
| aplicada na worktree | 0 | 0.0% | 0.0%–14.3% |
| build ok | 0 | 0.0% | 0.0%–14.3% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–14.3% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| external_dependency_candidate | 17 |
| success | 6 |

### Funil por origem

| etapa | app (n=6) | library (n=17) |
|---|---|---|
| importado | 6 (100.0%) | 17 (100.0%) |
| analisado pelo LLM | 6 (100.0%) | 17 (100.0%) |
| violação confirmada | 0 (0.0%) | 2 (11.8%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=8) | GCMParameterSpecSpec (n=3) | IvChainJunctionSpec (n=4) | IvParameterSpecSpec (n=2) | KeyStoreSpec (n=2) | SecretKeySpecSpec (n=4) |
|---|---|---|---|---|---|---|
| importado | 8 (100.0%) | 3 (100.0%) | 4 (100.0%) | 2 (100.0%) | 2 (100.0%) | 4 (100.0%) |
| analisado pelo LLM | 8 (100.0%) | 3 (100.0%) | 4 (100.0%) | 2 (100.0%) | 2 (100.0%) | 4 (100.0%) |
| violação confirmada | 0 (0.0%) | 0 (0.0%) | 2 (50.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 8 | 13 | 23 |
| **total** | 2 | 8 | 13 | 23 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 16 |
| unknown | 5 |
| non_security | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| bytecode (cache do Gradle) | 17 | 0 | 17 |
| código-fonte | 6 | 0 | 6 |
| **total** | 23 | 0 | 23 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| bytecode (cache do Gradle) | 2 | 7 | 8 | 17 |
| código-fonte | 0 | 1 | 5 | 6 |
| **total** | 2 | 8 | 13 | 23 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| CipherSpec | 0 | 5 | 3 | 8 |
| SecretKeySpecSpec | 0 | 0 | 4 | 4 |
| IvChainJunctionSpec | 2 | 1 | 1 | 4 |
| GCMParameterSpecSpec | 0 | 0 | 3 | 3 |
| KeyStoreSpec | 0 | 0 | 2 | 2 |
| IvParameterSpecSpec | 0 | 2 | 0 | 2 |
| **total** | 2 | 8 | 13 | 23 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| de.jepfa.yapm.debug_202006 | decryptInternal | IvChainJunctionSpec | biblioteca | tink-crypto/tink-java | no_safe_fix |
| de.jepfa.yapm.debug_202006 | decrypt | IvChainJunctionSpec | biblioteca | tink-crypto/tink-java | no_safe_fix |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| de.jepfa.yapm.debug_202006 | 23 | 6 | 23 | 2 | 0 | 0 | 2 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 6 | 0 | 1 | 5 |
| library | 17 | 2 | 7 | 8 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 8 | 0 | 5 | 3 |
| GCMParameterSpecSpec | 3 | 0 | 0 | 3 |
| IvChainJunctionSpec | 4 | 2 | 1 | 1 |
| IvParameterSpecSpec | 2 | 0 | 2 | 0 |
| KeyStoreSpec | 2 | 0 | 0 | 2 |
| SecretKeySpecSpec | 4 | 0 | 0 | 4 |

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
| run | 23 | 109 | 0 | 1.4 | 1.7 | 0.0 | 1.8 |
