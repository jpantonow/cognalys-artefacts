# Estatísticas — run

Findings: 7. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 7 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 7, mediana 7, máximo 7.
- **Label do monitor:** reuse-after-final 5 (71.4%), not-observed 2 (28.6%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MacSpec | 4 | 57.1% |
| CipherSpec | 2 | 28.6% |
| GCMParameterSpecSpec | 1 | 14.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 28.6% | 8.2%–64.1% |
| issue para o mantenedor do app | 1 | 14.3% | 2.6%–51.3% |
| evidência insuficiente | 4 | 57.1% | 25.0%–84.2% |

Os 2 PRs prontos tocam 1 métodos distintos: findings de specs diferentes no mesmo método geram patches que se sobrepõem e devem ser revisados juntos.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| evidência insuficiente | resolvido junto com <init> | 3 |
| issue para o mantenedor do app | vitorpamplona/amethyst | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | reuse-after-final | total |
|---|---|---|---|
| evidência insuficiente | 1 | 3 | 4 |
| PR pronto | 1 | 1 | 2 |
| issue para o mantenedor do app | 0 | 1 | 1 |
| **total** | 2 | 5 | 7 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | MacSpec | total |
|---|---|---|---|---|
| evidência insuficiente | 0 | 0 | 4 | 4 |
| PR pronto | 1 | 1 | 0 | 2 |
| issue para o mantenedor do app | 1 | 0 | 0 | 1 |
| **total** | 2 | 1 | 4 | 7 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 7 | 100.0% | 64.6%–100.0% |
| analisado pelo LLM | 7 | 100.0% | 64.6%–100.0% |
| violação confirmada | 3 | 42.9% | 15.8%–75.0% |
| correção proposta | 3 | 42.9% | 15.8%–75.0% |
| solução gerada | 2 | 28.6% | 8.2%–64.1% |
| aplicada na worktree | 2 | 28.6% | 8.2%–64.1% |
| build ok | 2 | 28.6% | 8.2%–64.1% |
| PR pronto (commit) | 2 | 28.6% | 8.2%–64.1% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 7 |

### Funil por label do monitor

| etapa | not-observed (n=2) | reuse-after-final (n=5) |
|---|---|---|
| importado | 2 (100.0%) | 5 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 5 (100.0%) |
| violação confirmada | 1 (50.0%) | 2 (40.0%) |
| correção proposta | 1 (50.0%) | 2 (40.0%) |
| solução gerada | 1 (50.0%) | 1 (20.0%) |
| aplicada na worktree | 1 (50.0%) | 1 (20.0%) |
| build ok | 1 (50.0%) | 1 (20.0%) |
| PR pronto (commit) | 1 (50.0%) | 1 (20.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | GCMParameterSpecSpec (n=1) | MacSpec (n=4) |
|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 4 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 4 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) | 0 (0.0%) |
| correção proposta | 2 (100.0%) | 1 (100.0%) | 0 (0.0%) |
| solução gerada | 1 (50.0%) | 1 (100.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (50.0%) | 1 (100.0%) | 0 (0.0%) |
| build ok | 1 (50.0%) | 1 (100.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (50.0%) | 1 (100.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 0 | 0 | 4 | 4 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 3 | 0 | 0 | 3 |
| **total** | 3 | 0 | 4 | 7 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| unknown | 4 |
| non_security | 2 |
| not_established | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 7 | 0 | 7 |
| **total** | 7 | 0 | 7 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 3 | 0 | 4 | 7 |
| **total** | 3 | 0 | 4 | 7 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MacSpec | 0 | 0 | 4 | 4 |
| CipherSpec | 2 | 0 | 0 | 2 |
| GCMParameterSpecSpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 4 | 7 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.vitorpamplona.amethyst.debug_464 | decrypt | GCMParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +5/-9 | Generate random IVs for AES-GCM encryption |  |
| com.vitorpamplona.amethyst.debug_464 | decrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +3/-9 | Create a fresh Cipher for each crypto operation |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| com.vitorpamplona.amethyst.debug_464 | encrypt | CipherSpec | app | vitorpamplona/amethyst | generation_blocked |

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps, ≥1 issue: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.vitorpamplona.amethyst.debug_464 | 7 | 7 | 7 | 3 | 3 | 2 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 2 | 1 | 0 | 1 |
| reuse-after-final | 5 | 2 | 0 | 3 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 2 | 2 | 0 | 0 |
| GCMParameterSpecSpec | 1 | 1 | 0 | 0 |
| MacSpec | 4 | 0 | 0 | 4 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 2 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.vitorpamplona.amethyst.debug_464.apk | :amethyst:assembleFdroidDebug | success | – | sucesso |
| com.vitorpamplona.amethyst.debug_464.apk | :amethyst:assembleFdroidDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 2 | 15 | 0 | 0.2 | 0.2 | 0.1 | 0.4 |
