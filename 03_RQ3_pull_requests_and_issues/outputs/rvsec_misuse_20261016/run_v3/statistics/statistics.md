# Estatísticas — run_v3

Findings: 3. Execuções lidas: run_v2, run_v3.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.

### Findings por especificação

| especificação | n | % |
|---|---|---|
| PBEKeySpecSpec | 1 | 33.3% |
| SecretKeyFactorySpec | 1 | 33.3% |
| MessageDigestSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 3 | 100.0% | 43.8%–100.0% |

Dos 3 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 3 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

Os 3 PRs prontos tocam 2 métodos distintos: findings de specs diferentes no mesmo método geram patches que se sobrepõem e devem ser revisados juntos.

2 dos 3 PRs prontos passaram por uma revisão de comportamento anterior à atual (ou por nenhuma): reexecute-os antes de aprovar a publicação.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| PR pronto | revisão anterior: reexecutar | 1 |
| PR pronto | resolvido junto com getKeyFromPassphrase; revisão anterior: reexecutar | 1 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | PBEKeySpecSpec | SecretKeyFactorySpec | total |
|---|---|---|---|---|
| PR pronto | 1 | 1 | 1 | 3 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 3 | 100.0% | 43.8%–100.0% |
| aplicada na worktree | 3 | 100.0% | 43.8%–100.0% |
| build ok | 3 | 100.0% | 43.8%–100.0% |
| PR pronto (commit) | 3 | 100.0% | 43.8%–100.0% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (revisão) | 3 | 100.0% | 43.8%–100.0% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | PBEKeySpecSpec (n=1) | SecretKeyFactorySpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| build ok | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |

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
| confirmed | 2 |
| not_established | 1 |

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
| PBEKeySpecSpec | 1 | 0 | 0 | 1 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| SecretKeyFactorySpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | getKeyFromPassphrase | PBEKeySpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +215/-67 | Version passphrase derivation and use explicit key lengths |  |
| org.jimvixx.smsecure.debug_10400 | getKeyFromPassphrase | SecretKeyFactorySpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +215/-67 | Version passphrase derivation and use explicit key lengths |  |
| org.jimvixx.smsecure.debug_10400 | <init> | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +1/-1 | Use SHA-256 for conversation stable IDs |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400 | 3 | 3 | 3 | 3 | 3 | 3 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| PBEKeySpecSpec | 1 | 1 | 0 | 0 |
| SecretKeyFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_v2 × run_v3 | 1 | 1 (100.0%) | 1 (100.0%) | – |

Atenção: se o código do pipeline mudou entre as execuções, a diferença mistura o efeito das mudanças com a variação do LLM. Para medir só a variação, compare execuções com o código congelado.

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 2 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.jimvixx.smsecure.debug_10400.apk | :app:assembleDebugAndroidTest | success | – | sucesso |
| org.jimvixx.smsecure.debug_10400.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v3 | 2 | 19 | 0 | 0.3 | 0.4 | 0.1 | 0.5 |
