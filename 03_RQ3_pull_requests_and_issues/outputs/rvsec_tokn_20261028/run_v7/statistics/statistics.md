# Estatísticas — run_v7

Findings: 3. Execuções lidas: run_v7.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Label do monitor:** not-observed 2 (66.7%), sequence 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyStoreSpec | 1 | 33.3% |
| GCMParameterSpecSpec | 1 | 33.3% |
| CipherSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| violação sem impacto de segurança | 3 | 100.0% | 43.8%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | analisado junto com decrypt; GCMParameterSpec is documented as carrying the IV and authentication-tag length for GCM (WEB-001). The Cipher documentation and Java cryptography guidance require decryption of a corresponding GCM ciphertext to use the same GCM parameters, including its IV (WEB-006). Here decrypt reconstructs those parameters from the serialized record (CLM-002, CLM-004). Generating or substituting a fresh IV at this point would cause authenticated decryption of existing ciphertext to fail; supplying an application-generated encryption IV is not an equivalent alternative for an AndroidKeyStore key. | 2 |
| violação sem impacto de segurança | GCMParameterSpec is documented as carrying the IV and authentication-tag length for GCM (WEB-001). The Cipher documentation and Java cryptography guidance require decryption of a corresponding GCM ciphertext to use the same GCM parameters, including its IV (WEB-006). Here decrypt reconstructs those parameters from the serialized record (CLM-002, CLM-004). Generating or substituting a fresh IV at this point would cause authenticated decryption of existing ciphertext to fail; supplying an application-generated encryption IV is not an equivalent alternative for an AndroidKeyStore key. | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| violação sem impacto de segurança | 2 | 1 | 3 |
| **total** | 2 | 1 | 3 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | KeyStoreSpec | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 1 | 3 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 0 | 0.0% | 0.0%–56.2% |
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

| etapa | not-observed (n=2) | sequence (n=1) |
|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=1) | GCMParameterSpecSpec (n=1) | KeyStoreSpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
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
| NO_SAFE_FIX | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 0 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| non_security | 3 |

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
| CipherSpec | 1 | 0 | 0 | 1 |
| GCMParameterSpecSpec | 1 | 0 | 0 | 1 |
| KeyStoreSpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps

≥1 confirmado: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| me.diamondforge.tokn.debug_22 | 3 | 3 | 3 | 3 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 2 | 2 | 0 | 0 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| GCMParameterSpecSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 1 | 1 | 0 | 0 |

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
| run_v7 | 1 | 6 | 0 | 0.1 | 0.1 | 0.0 | 0.1 |
