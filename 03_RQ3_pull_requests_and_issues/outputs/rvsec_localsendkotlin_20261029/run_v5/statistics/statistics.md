# Estatísticas — run_v5

Findings: 2. Execuções lidas: run_v4, run_v5.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (2 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.
- **Label do monitor:** creation-unobserved 1 (50.0%), sequence 1 (50.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyPairSpec | 1 | 50.0% |
| KeyStoreSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 50.0% | 9.5%–90.5% |
| violação sem impacto de segurança | 1 | 50.0% | 9.5%–90.5% |

Dos 1 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 1 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | analisado junto com loadOrCreateKeyStore, sem efeito no patch; The patch leaves KeyPairGenerator.getInstance("RSA"), initialize(KEY_SIZE_BITS), and generateKeyPair() unchanged. A runtime monitor will observe the same KeyPair-related calls, receiver state, ordering, and generated result at the reported KeyPairSpec location. | 1 |
| PR pronto | PR atribuído a este achado; loadOrCreateKeyStore [KeyPairSpec] ficou sem efeito no patch | 1 |

### Desfecho × label do monitor

| desfecho | creation-unobserved | sequence | total |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 0 | 1 |
| PR pronto | 0 | 1 | 1 |
| **total** | 1 | 1 | 2 |

### Desfecho × especificação

| desfecho | KeyPairSpec | KeyStoreSpec | total |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 0 | 1 |
| PR pronto | 0 | 1 | 1 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 2 | 100.0% | 34.2%–100.0% |
| correção proposta | 2 | 100.0% | 34.2%–100.0% |
| solução gerada | 1 | 50.0% | 9.5%–90.5% |
| aplicada na worktree | 1 | 50.0% | 9.5%–90.5% |
| build ok | 1 | 50.0% | 9.5%–90.5% |
| PR pronto (commit) | 1 | 50.0% | 9.5%–90.5% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–65.8% |
| PR pronto (revisão) | 1 | 50.0% | 9.5%–90.5% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| sem registro | 1 |
| success | 1 |

### Funil por label do monitor

| etapa | creation-unobserved (n=1) | sequence (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 1 (100.0%) |

### Funil por especificação

| etapa | KeyPairSpec (n=1) | KeyStoreSpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 1 (100.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| **total** | 2 | 0 | 0 | 2 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| (vazio) | 1 |
| unknown | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 1 | 0 | 1 |
| sem registro | 1 | 0 | 1 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 1 | 0 | 0 | 1 |
| sem registro | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyPairSpec | 1 | 0 | 0 | 1 |
| KeyStoreSpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.mouse233.localsendkotlin.debug_23 | loadOrCreateKeyStore | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +5/-1 | Store TLS keys with a KeyStore entry |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.mouse233.localsendkotlin.debug_23 | 2 | 2 | 2 | 2 | 2 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| creation-unobserved | 1 | 1 | 0 | 0 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyPairSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 8. Estabilidade

### Estabilidade entre execuções

| par de execuções | analisados em ambas | mesma decisão | mesmo detector_violation | κ (detector_violation) |
|---|---|---|---|---|
| run_v4 × run_v5 | 2 | 2 (100.0%) | 2 (100.0%) | – |

Atenção: se o código do pipeline mudou entre as execuções, a diferença mistura o efeito das mudanças com a variação do LLM. Para medir só a variação, compare execuções com o código congelado.

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| io.github.mouse233.localsendkotlin.debug_23.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v5 | 1 | 6 | 0 | 0.0 | 0.1 | 0.1 | 0.1 |
