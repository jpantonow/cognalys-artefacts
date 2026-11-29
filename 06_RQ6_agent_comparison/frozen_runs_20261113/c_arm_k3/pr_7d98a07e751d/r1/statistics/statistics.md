# Estatísticas — r1

Findings: 2. Execuções lidas: r1.

## 1. Visão geral

- **Findings:** 2 em **1 apps** (2 especificações).
- **Findings por app:** mínimo 2, mediana 2, máximo 2.
- **Label do monitor:** sequence 1 (50.0%), not-observed 1 (50.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyGeneratorSpec | 1 | 50.0% |
| CipherSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 50.0% | 9.5%–90.5% |
| violação sem impacto de segurança | 1 | 50.0% | 9.5%–90.5% |

Dos 1 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 1 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

1 dos 1 PRs prontos só ficaram de pé depois de um redraft após recusa (checagens semânticas ou revisão de comportamento) ou de um replan (detalhe "após ..."): leia-os primeiro.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| PR pronto | PR atribuído a este achado; seal [CipherSpec] ficou sem efeito no patch; após 1 redraft | 1 |
| violação sem impacto de segurança | analisado junto com getOrCreateKey, sem efeito no patch; The existing-key retrieval and Cipher.init path remain unchanged; changing generator instances on retries does not establish a different key source at the reported call. | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| violação sem impacto de segurança | 1 | 0 | 1 |
| PR pronto | 0 | 1 | 1 |
| **total** | 1 | 1 | 2 |

### Desfecho × especificação

| desfecho | CipherSpec | KeyGeneratorSpec | total |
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
| success | 1 |
| sem registro | 1 |

### Funil por label do monitor

| etapa | not-observed (n=1) | sequence (n=1) |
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

| etapa | CipherSpec (n=1) | KeyGeneratorSpec (n=1) |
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
| not_established | 1 |
| (vazio) | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| sem registro | 1 | 0 | 1 |
| código-fonte | 1 | 0 | 1 |
| **total** | 2 | 0 | 2 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| sem registro | 1 | 0 | 0 | 1 |
| código-fonte | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| KeyGeneratorSpec | 1 | 0 | 0 | 1 |
| CipherSpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1 | getOrCreateKey | KeyGeneratorSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +225/-1 | Use a fresh key generator for each Keystore retry |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1 | 2 | 2 | 2 | 2 | 2 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 1 | 1 | 0 | 0 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| KeyGeneratorSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1.apk | :androidApp:testDebugUnitTest | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | reaproveitadas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|---|
| r1 | 1 | 13 | 0 | 0 | 0.2 | 0.2 | 0.0 | 0.2 |
