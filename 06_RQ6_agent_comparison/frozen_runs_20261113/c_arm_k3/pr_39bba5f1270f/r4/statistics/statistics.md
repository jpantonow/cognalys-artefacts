# Estatísticas — r4

Findings: 1. Execuções lidas: r4.

## 1. Visão geral

- **Findings:** 1 em **1 apps** (1 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| GCMParameterSpecSpec | 1 | 100.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 100.0% | 20.7%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | Every IV spec this method builds reaches only decryptions, and commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt encrypts with Cipher.init(ENCRYPT_MODE, key) and no parameter spec, then keeps the IV the cipher returns: the provider generated that IV from its own random source, and the IV reaching the spec is that one, read back for decryption. What the detector's report means: NOT OBSERVED: the runtime monitor tracks the producers a rule requires by object identity within one process, and saw none for this object. No admitted producer was seen (e.g. SecureRandom for an IV, salt or seed; Key.getEncoded() for key bytes). The monitor cannot tell innocent cases -- bytes read back from storage, an IV parsed from the ciphertext, a producer it does not see -- from the defective one: bytes that are constants compiled into the application or derived from constants. Where the bytes come from decides it. | 1 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 1 | 100.0% | 20.7%–100.0% |
| analisado pelo LLM | 1 | 100.0% | 20.7%–100.0% |
| violação confirmada | 0 | 0.0% | 0.0%–79.3% |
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
| NO_SAFE_FIX | 0 | 0 | 1 | 1 |
| **total** | 0 | 0 | 1 | 1 |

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
| código-fonte | 0 | 0 | 1 | 1 |
| **total** | 0 | 0 | 1 | 1 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| GCMParameterSpecSpec | 0 | 0 | 1 | 1 |
| **total** | 0 | 0 | 1 | 1 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps



| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.vitorpamplona.amethyst.debug_464 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |  |  |  |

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
| r4 | 1 | 5 | 0 | 0 | 0.0 | 0.1 | 0.0 | 0.1 |
