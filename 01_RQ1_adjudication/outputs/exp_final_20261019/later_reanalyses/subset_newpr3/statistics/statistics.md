# Estatísticas — subset_newpr3

Findings: 2. Execuções lidas: subset_newpr3.

## 1. Visão geral

- **Findings:** 2 em **2 apps** (2 especificações).
- **Findings por app:** mínimo 1, mediana 1, máximo 1.
- **Outcome do pacote:** primary 1 (50.0%), severe-constant 1 (50.0%)
- **Label do monitor:** violation 1 (50.0%), not-observed 1 (50.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 1 | 50.0% |
| SecureRandomSpec | 1 | 50.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 100.0% | 34.2%–100.0% |

### Desfecho × outcome do pacote

| desfecho | primary | severe-constant | total |
|---|---|---|---|
| PR pronto | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

### Desfecho × label do monitor

| desfecho | not-observed | violation | total |
|---|---|---|---|
| PR pronto | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | SecureRandomSpec | total |
|---|---|---|---|
| PR pronto | 1 | 1 | 2 |
| **total** | 1 | 1 | 2 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 2 | 100.0% | 34.2%–100.0% |
| analisado pelo LLM | 2 | 100.0% | 34.2%–100.0% |
| violação confirmada | 2 | 100.0% | 34.2%–100.0% |
| correção proposta | 2 | 100.0% | 34.2%–100.0% |
| solução gerada | 2 | 100.0% | 34.2%–100.0% |
| aplicada na worktree | 2 | 100.0% | 34.2%–100.0% |
| build ok | 2 | 100.0% | 34.2%–100.0% |
| PR pronto (commit) | 2 | 100.0% | 34.2%–100.0% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 2 |

### Funil por outcome do pacote

| etapa | primary (n=1) | severe-constant (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 1 (100.0%) |
| build ok | 1 (100.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (100.0%) | 1 (100.0%) |

### Funil por label do monitor

| etapa | not-observed (n=1) | violation (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 1 (100.0%) |
| build ok | 1 (100.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (100.0%) | 1 (100.0%) |

### Funil por especificação

| etapa | MessageDigestSpec (n=1) | SecureRandomSpec (n=1) |
|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 1 (100.0%) |
| build ok | 1 (100.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (100.0%) | 1 (100.0%) |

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
| not_established | 2 |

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
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| SecureRandomSpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 0 | 2 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.quantumbadger.redreader_117 | sha1 | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 3 | +277/-12 | Replace SHA-1 database filename digests with SHA-256 |  |
| rocks.poopjournal.metadataremover_20020 | <clinit> | SecureRandomSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success_on_analyzed_revision | sim | 1 | +1/-1 | Use self-seeded SecureRandom in MainViewModel |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 correção proposta: 2 de 2 apps, ≥1 PR pronto: 2 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.quantumbadger.redreader_117 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |
| rocks.poopjournal.metadataremover_20020 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| primary | 1 | 1 | 0 | 0 |
| severe-constant | 1 | 1 | 0 | 0 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 1 | 1 | 0 | 0 |
| violation | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 1 | 1 | 0 | 0 |
| SecureRandomSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.quantumbadger.redreader_117.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| subset_newpr3 | 2 | 14 | 0 | 0.1 | 0.2 | 0.0 | 0.2 |
