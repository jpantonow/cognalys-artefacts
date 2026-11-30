# Estatísticas — run

Findings: 14. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 14 em **1 apps** (7 especificações).
- **Findings por app:** mínimo 14, mediana 14, máximo 14.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MacSpec | 4 | 28.6% |
| PBEKeySpecSpec | 2 | 14.3% |
| SecretKeyFactorySpec | 2 | 14.3% |
| CipherSpec | 2 | 14.3% |
| SecretKeySpecSpec | 2 | 14.3% |
| KeyGeneratorSpec | 1 | 7.1% |
| MessageDigestSpec | 1 | 7.1% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 7.1% | 1.3%–31.5% |
| correção proposta, reprovada antes de gerar | 1 | 7.1% | 1.3%–31.5% |
| issue para o mantenedor do app | 6 | 42.9% | 21.4%–67.4% |
| falso positivo reconhecido | 5 | 35.7% | 16.3%–61.2% |
| evidência insuficiente | 1 | 7.1% | 1.3%–31.5% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | jimvixx/ShortMessageSecure | 6 |

### Desfecho × especificação

| desfecho | CipherSpec | KeyGeneratorSpec | MacSpec | MessageDigestSpec | PBEKeySpecSpec | SecretKeyFactorySpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|---|---|
| issue para o mantenedor do app | 0 | 0 | 1 | 1 | 2 | 2 | 0 | 6 |
| falso positivo reconhecido | 1 | 0 | 2 | 0 | 0 | 0 | 2 | 5 |
| evidência insuficiente | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| PR pronto | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| correção proposta, reprovada antes de gerar | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| **total** | 2 | 1 | 4 | 1 | 2 | 2 | 2 | 14 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 14 | 100.0% | 78.5%–100.0% |
| analisado pelo LLM | 14 | 100.0% | 78.5%–100.0% |
| violação confirmada | 7 | 50.0% | 26.8%–73.2% |
| correção proposta | 7 | 50.0% | 26.8%–73.2% |
| solução gerada | 1 | 7.1% | 1.3%–31.5% |
| aplicada na worktree | 1 | 7.1% | 1.3%–31.5% |
| build ok | 1 | 7.1% | 1.3%–31.5% |
| PR pronto (commit) | 1 | 7.1% | 1.3%–31.5% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 14 |

### Funil por especificação

| etapa | CipherSpec (n=2) | KeyGeneratorSpec (n=1) | MacSpec (n=4) | MessageDigestSpec (n=1) | PBEKeySpecSpec (n=2) | SecretKeyFactorySpec (n=2) | SecretKeySpecSpec (n=2) |
|---|---|---|---|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 4 (100.0%) | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 4 (100.0%) | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) |
| violação confirmada | 0 (0.0%) | 1 (100.0%) | 1 (25.0%) | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 1 (100.0%) | 1 (25.0%) | 1 (100.0%) | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 0 | 6 | 1 | 7 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 7 | 0 | 0 | 7 |
| **total** | 7 | 6 | 1 | 14 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 8 |
| unknown | 3 |
| non_security | 2 |
| confirmed | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 14 | 0 | 14 |
| **total** | 14 | 0 | 14 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 7 | 6 | 1 | 14 |
| **total** | 7 | 6 | 1 | 14 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MacSpec | 1 | 3 | 0 | 4 |
| SecretKeyFactorySpec | 2 | 0 | 0 | 2 |
| CipherSpec | 0 | 1 | 1 | 2 |
| SecretKeySpecSpec | 0 | 2 | 0 | 2 |
| PBEKeySpecSpec | 2 | 0 | 0 | 2 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| KeyGeneratorSpec | 1 | 0 | 0 | 1 |
| **total** | 7 | 6 | 1 | 14 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | generateMacSecret | KeyGeneratorSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +2/-1 | Use HmacSHA256 for generated MAC secrets |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | generateIterationCount | PBEKeySpecSpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | generateIterationCount | SecretKeyFactorySpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | getKeyFromPassphrase | PBEKeySpecSpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | getKeyFromPassphrase | SecretKeyFactorySpec | app | jimvixx/ShortMessageSecure | generation_blocked |
| org.jimvixx.smsecure.debug_10400 | getMacBody | MacSpec | app | jimvixx/ShortMessageSecure | collateral_constraint_violation |
| org.jimvixx.smsecure.debug_10400 | <init> | MessageDigestSpec | app | jimvixx/ShortMessageSecure | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | 14 | 14 | 14 | 7 | 7 | 1 | 6 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 2 | 0 | 1 | 1 |
| KeyGeneratorSpec | 1 | 1 | 0 | 0 |
| MacSpec | 4 | 1 | 3 | 0 |
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| PBEKeySpecSpec | 2 | 2 | 0 | 0 |
| SecretKeyFactorySpec | 2 | 2 | 0 | 0 |
| SecretKeySpecSpec | 2 | 0 | 2 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 14 | 95 | 0 | 1.2 | 1.9 | 0.1 | 2.0 |
