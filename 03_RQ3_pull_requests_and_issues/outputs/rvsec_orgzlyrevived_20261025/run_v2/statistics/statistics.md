# Estatísticas — run_v2

Findings: 3. Execuções lidas: run_v2.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Label do monitor:** violation 1 (33.3%), not-observed 1 (33.3%), creation-unobserved 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 1 | 33.3% |
| KeyPairGeneratorSpec | 1 | 33.3% |
| KeyPairSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 33.3% | 6.1%–79.2% |
| violação sem impacto de segurança | 2 | 66.7% | 20.8%–93.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação sem impacto de segurança | Every proposed change leaves the calls the checker observes as they were: The reported initialize call remains in each algorithm branch and receives the same configured KeyGenParameterSpec as before. Replacing algorithm.algorithm with the corresponding identical KeyProperties constant and expanding the enum dispatch does not change the provider call sequence or the values observed at runtime. | 1 |
| violação sem impacto de segurança | resolvido junto com generateKeystoreNativeKey; Every proposed change leaves the calls the checker observes as they were: The reported initialize call remains in each algorithm branch and receives the same configured KeyGenParameterSpec as before. Replacing algorithm.algorithm with the corresponding identical KeyProperties constant and expanding the enum dispatch does not change the provider call sequence or the values observed at runtime. | 1 |

### Desfecho × label do monitor

| desfecho | creation-unobserved | not-observed | violation | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 0 | 2 |
| PR pronto | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 3 |

### Desfecho × especificação

| desfecho | KeyPairGeneratorSpec | KeyPairSpec | MessageDigestSpec | total |
|---|---|---|---|---|
| violação sem impacto de segurança | 1 | 1 | 0 | 2 |
| PR pronto | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 3 | 100.0% | 43.8%–100.0% |
| correção proposta | 3 | 100.0% | 43.8%–100.0% |
| solução gerada | 1 | 33.3% | 6.1%–79.2% |
| aplicada na worktree | 1 | 33.3% | 6.1%–79.2% |
| build ok | 1 | 33.3% | 6.1%–79.2% |
| PR pronto (commit) | 1 | 33.3% | 6.1%–79.2% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por label do monitor

| etapa | creation-unobserved (n=1) | not-observed (n=1) | violation (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

### Funil por especificação

| etapa | KeyPairGeneratorSpec (n=1) | KeyPairSpec (n=1) | MessageDigestSpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |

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
| unknown | 2 |
| non_security | 1 |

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
| KeyPairGeneratorSpec | 1 | 0 | 0 | 1 |
| KeyPairSpec | 1 | 0 | 0 | 1 |
| MessageDigestSpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 0 | 0 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.orgzlyrevived.debug_292 | sha1 | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +3/-3 | Replace SHA-1 note hashes with SHA-256 |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.orgzlyrevived.debug_292 | 3 | 3 | 3 | 3 | 3 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| creation-unobserved | 1 | 1 | 0 | 0 |
| not-observed | 1 | 1 | 0 | 0 |
| violation | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyPairGeneratorSpec | 1 | 1 | 0 | 0 |
| KeyPairSpec | 1 | 1 | 0 | 0 |
| MessageDigestSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.orgzlyrevived.debug_292.apk | :app:assembleFdroidDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v2 | 2 | 17 | 0 | 0.1 | 0.2 | 0.1 | 0.3 |
