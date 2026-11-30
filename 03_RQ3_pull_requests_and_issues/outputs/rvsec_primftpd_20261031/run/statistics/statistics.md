# Estatísticas — run

Findings: 7. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 7 em **1 apps** (5 especificações).
- **Findings por app:** mínimo 7, mediana 7, máximo 7.
- **Label do monitor:** violation 5 (71.4%), not-observed 2 (28.6%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SecretKeySpecSpec | 2 | 28.6% |
| CipherSpec | 2 | 28.6% |
| MessageDigestSpec | 1 | 14.3% |
| IvParameterSpecSpec | 1 | 14.3% |
| KeyPairSpec | 1 | 14.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| correção não gerada | 4 | 57.1% | 25.0%–84.2% |
| issue para o mantenedor do app | 1 | 14.3% | 2.6%–51.3% |
| violação sem impacto de segurança | 2 | 28.6% | 8.2%–64.1% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| correção não gerada | analisado junto com init; REPORTED_VALUE_UNTOUCHED | 2 |
| issue para o mantenedor do app | wolpi/prim-ftpd | 1 |
| correção não gerada | REPORTED_VALUE_UNTOUCHED | 1 |
| violação sem impacto de segurança | The reported `new SecretKeySpec(key, algorithm)` use is documented API usage: SecretKeySpec is a raw secret-key specification constructed from key material and an algorithm name (WEB-001), and ARCFOUR is listed as a standard Java SecretKey algorithm name (WEB-002). Replacing that algorithm name or the associated RC4 Cipher transformation solely to satisfy the allow-lists necessarily changes the cipher the code selects and therefore what it protects and interoperates with; it is not a behavior-preserving local repair. | 1 |
| violação sem impacto de segurança | analisado junto com init; The reported `new SecretKeySpec(key, algorithm)` use is documented API usage: SecretKeySpec is a raw secret-key specification constructed from key material and an algorithm name (WEB-001), and ARCFOUR is listed as a standard Java SecretKey algorithm name (WEB-002). Replacing that algorithm name or the associated RC4 Cipher transformation solely to satisfy the allow-lists necessarily changes the cipher the code selects and therefore what it protects and interoperates with; it is not a behavior-preserving local repair. | 1 |
| correção não gerada | SYMBOL_NOT_DECLARED_IN_REPOSITORY | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | violation | total |
|---|---|---|---|
| correção não gerada | 2 | 2 | 4 |
| violação sem impacto de segurança | 0 | 2 | 2 |
| issue para o mantenedor do app | 0 | 1 | 1 |
| **total** | 2 | 5 | 7 |

### Desfecho × especificação

| desfecho | CipherSpec | IvParameterSpecSpec | KeyPairSpec | MessageDigestSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|
| correção não gerada | 1 | 1 | 1 | 0 | 1 | 4 |
| violação sem impacto de segurança | 1 | 0 | 0 | 0 | 1 | 2 |
| issue para o mantenedor do app | 0 | 0 | 0 | 1 | 0 | 1 |
| **total** | 2 | 1 | 1 | 1 | 2 | 7 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 7 | 100.0% | 64.6%–100.0% |
| analisado pelo LLM | 7 | 100.0% | 64.6%–100.0% |
| violação confirmada | 7 | 100.0% | 64.6%–100.0% |
| correção proposta | 7 | 100.0% | 64.6%–100.0% |
| solução gerada | 0 | 0.0% | 0.0%–35.4% |
| aplicada na worktree | 0 | 0.0% | 0.0%–35.4% |
| build ok | 0 | 0.0% | 0.0%–35.4% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–35.4% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–35.4% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–35.4% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 7 |

### Funil por label do monitor

| etapa | not-observed (n=2) | violation (n=5) |
|---|---|---|
| importado | 2 (100.0%) | 5 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 5 (100.0%) |
| violação confirmada | 2 (100.0%) | 5 (100.0%) |
| correção proposta | 2 (100.0%) | 5 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | IvParameterSpecSpec (n=1) | KeyPairSpec (n=1) | MessageDigestSpec (n=1) | SecretKeySpecSpec (n=2) |
|---|---|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| correção proposta | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 7 | 0 | 0 | 7 |
| **total** | 7 | 0 | 0 | 7 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 5 |
| non_security | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 7 | 0 | 7 |
| **total** | 7 | 0 | 7 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 7 | 0 | 0 | 7 |
| **total** | 7 | 0 | 0 | 7 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SecretKeySpecSpec | 2 | 0 | 0 | 2 |
| CipherSpec | 2 | 0 | 0 | 2 |
| IvParameterSpecSpec | 1 | 0 | 0 | 1 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| KeyPairSpec | 1 | 0 | 0 | 1 |
| **total** | 7 | 0 | 0 | 7 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| org.primftpd.debug_71 | fingerprint | MessageDigestSpec | app | wolpi/prim-ftpd | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.primftpd.debug_71 | 7 | 7 | 7 | 7 | 7 | 0 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 2 | 2 | 0 | 0 |
| violation | 5 | 5 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 2 | 2 | 0 | 0 |
| IvParameterSpecSpec | 1 | 1 | 0 | 0 |
| KeyPairSpec | 1 | 1 | 0 | 0 |
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| SecretKeySpecSpec | 2 | 2 | 0 | 0 |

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
| run | 4 | 65 | 1 | 1.3 | 1.3 | 0.0 | 1.3 |
