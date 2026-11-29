# Estatísticas — r2

Findings: 1. Execuções lidas: r2.

## 1. Visão geral

- **Findings:** 1 em **1 apps** (1 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 1 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| violação confirmada sem correção segura | 1 | 100.0% | 20.7%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação confirmada sem correção segura | The adjudicated strategy prohibits changing the SHA1 wrapper until the comparison values and consumers are established. Changing the wrapper alone could prevent intended signatures from matching. [C3, C5]; A coordinated comparison edit cannot be specified: the expected values, their origins, and the certificates needed to derive replacement values are not supplied. Exact source for the fingerprint text-view caller is also absent from the manifest. [C3, C5]; Hardcoding SHA-256 at the reported factory call would discard the hash argument and leave the comparison contract unresolved; retaining SHA1 through another API would evade the runtime check. [C1, C4]; Among the identified caller paths, only Helper.java has exact source available in the manifest; no second necessary editable path is established. [C3] | 1 |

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
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| **total** | 1 | 0 | 0 | 1 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps

≥1 confirmado: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| eu.faircode.email_2322 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |  |  |  |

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
| r2 | 1 | 7 | 0 | 0 | 0.1 | 0.1 | 0.0 | 0.1 |
