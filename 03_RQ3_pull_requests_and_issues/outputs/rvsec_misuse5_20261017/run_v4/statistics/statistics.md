# Estatísticas — run_v4

Findings: 2. Execuções lidas: run_v2, run_v4.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (2 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| TrustManagerFactorySpec | 1 | 50.0% |
| SSLContextSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| violação sem impacto de segurança | 2 | 100.0% | 34.2%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | TrustManagerFactory.init(KeyStore) documents that a null KeyStore is permitted (C-005, citing official API documentation WEB-001). Here the null argument is intentionally forwarded to factory.init(null) for the system-trust-manager path (C-004). Replacing it with an explicitly constructed or empty KeyStore would not be the same documented platform-default selection and would change the trust material the client accepts. | 1 |
| violação sem impacto de segurança | The constructor uses SSLContext.init(null, new TrustManager[] { trustManager }, null), which is documented API use: the official SSLContext documentation states that null key-manager arrays are permitted and cause the provider to search for an appropriate highest-priority KeyManagerFactory (WEB-001). Replacing null with an explicit manager array would select and initialize key-manager material through a potentially different path and can change the credentials/default client-authentication behavior the platform selects. No evidence establishes an explicit KeyManagerFactory construction that is identical to this platform-default selection. | 1 |

### Desfecho × especificação

| desfecho | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 2 | 100.0% | 34.2%–100.0% |
| correção proposta | 0 | 0.0% | 0.0%–65.8% |
| solução gerada | 0 | 0.0% | 0.0%–65.8% |
| aplicada na worktree | 0 | 0.0% | 0.0%–65.8% |
| build ok | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–65.8% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |

### Funil por especificação

| etapa | SSLContextSpec (n=1) | TrustManagerFactorySpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| non_security | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 2 | 0 | 2 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SSLContextSpec | 1 | 0 | 0 | 1 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps

≥1 confirmado: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| de.danoeh.antennapod.debug_3120395 | 2 | 2 | 2 | 2 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| SSLContextSpec | 1 | 1 | 0 | 0 |
| TrustManagerFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_v2 × run_v4 | 2 | 1 (50.0%) | 2 (100.0%) | – |

Atenção: se o código do pipeline mudou entre as execuções, a diferença mistura o efeito das mudanças com a variação do LLM. Para medir só a variação, compare execuções com o código congelado.

## 9. Builds

### Builds de validação

| causa | n |
|---|---|

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v4 | 2 | 11 | 0 | 0.1 | 0.1 | 0.0 | 0.2 |
