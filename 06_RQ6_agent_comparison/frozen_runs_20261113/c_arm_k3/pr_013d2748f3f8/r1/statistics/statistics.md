# Estatísticas — r1

Findings: 1. Execuções lidas: r1.

## 1. Visão geral

- **Findings:** 1 em **1 apps** (1 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| CipherSpec | 1 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| violação confirmada sem correção segura | 1 | 100.0% | 20.7%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação confirmada sem correção segura | No supported edit can be selected without changing the adjudicated constraints. In CryptoManager.encrypt, the reported Cipher.init must receive a key whose admitted producer was observed, while the existing key and stored settings must remain usable. [C1, C2, C4]; Generating a key under the existing alias risks replacing the key needed for old settings. Generating a separate encryption key would require a new way to persist or recover it and thus a stored-format or key-management change that the adjudication does not authorize. [C3, C4]; Passing createKey’s result directly on first creation does not establish a producer for an already stored entry, and the evidence does not establish that it would change the reported call’s object or order on first use. [C1, C2]; Retrieving the existing entry through another platform getter, or making a separate generator call, does not establish an admitted generator for the key passed to Cipher.init. A wrapper around the same key would evade rather than satisfy the monitored constraint. [C1, C4]; UserSettingsSerializer requires no independent edit while the key and format remain unchanged. Adding a second path solely to satisfy the multi-file validation would be a cosmetic rewrite, not a change to the reported constraint. | 1 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 1 | 100.0% | 20.7%–100.0% |
| analisado pelo LLM | 1 | 100.0% | 20.7%–100.0% |
| violação confirmada | 1 | 100.0% | 20.7%–100.0% |
| correção proposta | 0 | 0.0% | 0.0%–79.3% |
| solução gerada | 0 | 0.0% | 0.0%–79.3% |
| aplicada na worktree | 0 | 0.0% | 0.0%–79.3% |
| build ok | 0 | 0.0% | 0.0%–79.3% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–79.3% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–79.3% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–79.3% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 1 |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 1 | 0 | 1 |
| **total** | 1 | 0 | 1 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| CipherSpec | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps

≥1 confirmado: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.yogeshpaliyal.keypass.debug_1442 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|

## 10. Custo

| execução | findings | chamadas LLM | falhas | reaproveitadas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|---|
| r1 | 1 | 7 | 0 | 0 | 0.1 | 0.1 | 0.0 | 0.1 |
