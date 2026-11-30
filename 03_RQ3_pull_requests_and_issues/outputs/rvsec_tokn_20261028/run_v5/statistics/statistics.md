# Estatísticas — run_v5

Findings: 4. Execuções lidas: run_v4, run_v5.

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
| não analisado | 4 | 100.0% | 51.0%–100.0% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| não analisado | resolvido junto com encrypt; falha na chamada ao LLM | 3 |
| não analisado | falha na chamada ao LLM | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| não analisado | 3 | 1 | 4 |
| **total** | 3 | 1 | 4 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | KeyStoreSpec | total |
|---|---|---|---|---|
| não analisado | 2 | 1 | 1 | 4 |
| **total** | 2 | 1 | 1 | 4 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 4 | 100.0% | 51.0%–100.0% |
| analisado pelo LLM | 0 | 0.0% | 0.0%–49.0% |
| violação confirmada | 0 | 0.0% | 0.0%–49.0% |
| correção proposta | 0 | 0.0% | 0.0%–49.0% |
| solução gerada | 0 | 0.0% | 0.0%–49.0% |
| aplicada na worktree | 0 | 0.0% | 0.0%–49.0% |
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
| analisado pelo LLM | 0 (0.0%) | 0 (0.0%) |
| violação confirmada | 0 (0.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | GCMParameterSpecSpec (n=1) | KeyStoreSpec (n=1) |
|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| violação confirmada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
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
| **total** | 0 | 0 | 0 | 0 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 0 | 4 | 4 |
| **total** | 0 | 4 | 4 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| **total** | 0 | 0 | 0 | 0 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| **total** | 0 | 0 | 0 | 0 |

### Motivos de não análise

| motivo | n |
|---|---|
| falha na chamada ao LLM | 4 |

## 5. Correções, PRs e issues

Nenhuma correção gerada.

## 6. Apps



| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| me.diamondforge.tokn.debug_22 | 4 | 4 | 0 | 0 | 0 | 0 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_v4 × run_v5 | 0 | 0 (–) | 0 (–) | – |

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
| run_v5 | 1 | 2 | 1 | 0.2 | 0.2 | 0.0 | 0.2 |
