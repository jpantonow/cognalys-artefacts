# Estatísticas — run_v6

Findings: 5. Execuções lidas: run_v6.

## 1. Visão geral

- **Findings:** 5 em **1 apps** (4 especificações).
- **Findings por app:** mínimo 5, mediana 5, máximo 5.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MacSpec | 2 | 40.0% |
| PBEKeySpecSpec | 1 | 20.0% |
| SecretKeyFactorySpec | 1 | 20.0% |
| CipherSpec | 1 | 20.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| correção não gerada | 1 | 20.0% | 3.6%–62.4% |
| issue para o mantenedor do app | 3 | 60.0% | 23.1%–88.2% |
| violação confirmada sem correção segura | 1 | 20.0% | 3.6%–62.4% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | jimvixx/ShortMessageSecure | 2 |
| issue para o mantenedor do app | analisado junto com generateIterationCount; jimvixx/ShortMessageSecure | 1 |
| violação confirmada sem correção segura | No concrete producer edit can be selected: the adjudication requires the failed producer condition to be established before selecting a change, but neither the runtime report nor the supplied rule evidence identifies it. Changing the SecretKeyFactory call, its inputs or its algorithm would therefore be speculative and is not established to satisfy the reported predicate [C1, C2, C5].; A replacement cipher or key derivation would require proving compatibility with existing ciphertext; an unauthorized behavior-changing migration cannot be used instead [C2, C3, C4].; The three-argument PBEKeySpec in generateIterationCount is a separately reported benchmark call, not an established producer of the key supplied to the reported Cipher.init. Editing it alone would not establish a fix for this finding [C4, C5].; No second production file is identified as requiring a change, and without a concrete production change there is no altered logic for a new unit test to exercise. The requested two-path plan cannot be grounded in the packet. | 1 |
| correção não gerada | REPORTED_VALUE_UNTOUCHED | 1 |

### Desfecho × especificação

| desfecho | CipherSpec | MacSpec | PBEKeySpecSpec | SecretKeyFactorySpec | total |
|---|---|---|---|---|---|
| issue para o mantenedor do app | 0 | 1 | 1 | 1 | 3 |
| correção não gerada | 0 | 1 | 0 | 0 | 1 |
| violação confirmada sem correção segura | 1 | 0 | 0 | 0 | 1 |
| **total** | 1 | 2 | 1 | 1 | 5 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 5 | 100.0% | 56.6%–100.0% |
| analisado pelo LLM | 5 | 100.0% | 56.6%–100.0% |
| violação confirmada | 5 | 100.0% | 56.6%–100.0% |
| correção proposta | 4 | 80.0% | 37.6%–96.4% |
| solução gerada | 0 | 0.0% | 0.0%–43.4% |
| aplicada na worktree | 0 | 0.0% | 0.0%–43.4% |
| build ok | 0 | 0.0% | 0.0%–43.4% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–43.4% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–43.4% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–43.4% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 5 |

### Funil por especificação

| etapa | CipherSpec (n=1) | MacSpec (n=2) | PBEKeySpecSpec (n=1) | SecretKeyFactorySpec (n=1) |
|---|---|---|---|---|
| importado | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 4 | 0 | 0 | 4 |
| NO_SAFE_FIX | 1 | 0 | 0 | 1 |
| **total** | 5 | 0 | 0 | 5 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 4 |
| non_security | 1 |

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
| MacSpec | 2 | 0 | 0 | 2 |
| SecretKeyFactorySpec | 1 | 0 | 0 | 1 |
| CipherSpec | 1 | 0 | 0 | 1 |
| PBEKeySpecSpec | 1 | 0 | 0 | 1 |
| **total** | 5 | 0 | 0 | 5 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | generateIterationCount | PBEKeySpecSpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | generateIterationCount | SecretKeyFactorySpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | getMacBody | MacSpec | app | jimvixx/ShortMessageSecure | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | 5 | 5 | 5 | 5 | 4 | 0 | 3 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| MacSpec | 2 | 2 | 0 | 0 |
| PBEKeySpecSpec | 1 | 1 | 0 | 0 |
| SecretKeyFactorySpec | 1 | 1 | 0 | 0 |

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
| run_v6 | 4 | 61 | 0 | 1.1 | 1.1 | 0.0 | 1.1 |
