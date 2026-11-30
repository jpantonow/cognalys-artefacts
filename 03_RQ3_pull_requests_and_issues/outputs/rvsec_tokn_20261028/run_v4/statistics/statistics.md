# Estatísticas — run_v4

Findings: 4. Execuções lidas: run_v3, run_v4.

## 1. Visão geral

- **Findings:** 4 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 4, mediana 4, máximo 4.
- **Label do monitor:** not-observed 3 (75.0%), sequence 1 (25.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| CipherSpec | 2 | 50.0% |
| KeyStoreSpec | 1 | 25.0% |
| GCMParameterSpecSpec | 1 | 25.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| correção gerada, sem PR | 4 | 100.0% | 51.0%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| correção gerada, sem PR | resolvido junto com encrypt; build: failed (generated_patch) | 3 |
| correção gerada, sem PR | build: failed (generated_patch) | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| correção gerada, sem PR | 3 | 1 | 4 |
| **total** | 3 | 1 | 4 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | KeyStoreSpec | total |
|---|---|---|---|---|
| correção gerada, sem PR | 2 | 1 | 1 | 4 |
| **total** | 2 | 1 | 1 | 4 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 4 | 100.0% | 51.0%–100.0% |
| analisado pelo LLM | 4 | 100.0% | 51.0%–100.0% |
| violação confirmada | 4 | 100.0% | 51.0%–100.0% |
| correção proposta | 4 | 100.0% | 51.0%–100.0% |
| solução gerada | 4 | 100.0% | 51.0%–100.0% |
| aplicada na worktree | 4 | 100.0% | 51.0%–100.0% |
| build ok | 0 | 0.0% | 0.0%–49.0% |
| PR pronto (commit) | 0 | 0.0% | 0.0%–49.0% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–49.0% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–49.0% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 4 |

### Funil por label do monitor

| etapa | not-observed (n=3) | sequence (n=1) |
|---|---|---|
| importado | 3 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 1 (100.0%) |
| violação confirmada | 3 (100.0%) | 1 (100.0%) |
| correção proposta | 3 (100.0%) | 1 (100.0%) |
| solução gerada | 3 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 3 (100.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | GCMParameterSpecSpec (n=1) | KeyStoreSpec (n=1) |
|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 4 | 0 | 0 | 4 |
| **total** | 4 | 0 | 0 | 4 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 4 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 4 | 0 | 4 |
| **total** | 4 | 0 | 4 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 4 | 0 | 0 | 4 |
| **total** | 4 | 0 | 0 | 4 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| CipherSpec | 2 | 0 | 0 | 2 |
| GCMParameterSpecSpec | 1 | 0 | 0 | 1 |
| KeyStoreSpec | 1 | 0 | 0 | 1 |
| **total** | 4 | 0 | 0 | 4 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| me.diamondforge.tokn.debug_22 | encrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | – | – |  |  |
| me.diamondforge.tokn.debug_22 | getOrCreateKey | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | – | – |  |  |
| me.diamondforge.tokn.debug_22 | decrypt | GCMParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | – | – |  |  |
| me.diamondforge.tokn.debug_22 | decrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | – | – |  |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| me.diamondforge.tokn.debug_22 | 4 | 4 | 4 | 4 | 4 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 3 | 3 | 0 | 0 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 2 | 2 | 0 | 0 |
| GCMParameterSpecSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_v3 × run_v4 | 4 | 4 (100.0%) | 4 (100.0%) | – |

Atenção: se o código do pipeline mudou entre as execuções, a diferença mistura o efeito das mudanças com a variação do LLM. Para medir só a variação, compare execuções com o código congelado.

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| ambiente: processador de anotações | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| me.diamondforge.tokn.debug_22.apk | :core:security:testDebugUnitTest | failed | generated_patch | ambiente: processador de anotações |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v4 | 1 | 13 | 0 | 0.2 | 0.2 | 0.2 | 0.4 |
