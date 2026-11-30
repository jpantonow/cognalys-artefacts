# Estatísticas — run

Findings: 4. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 4 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 4, mediana 4, máximo 4.
- **Label do monitor:** not-observed 3 (75.0%), sequence 1 (25.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| CipherSpec | 2 | 50.0% |
| KeyStoreSpec | 1 | 25.0% |
| IvParameterSpecSpec | 1 | 25.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 3 | 75.0% | 30.1%–95.4% |
| correção gerada, sem PR | 1 | 25.0% | 4.6%–69.9% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| correção gerada, sem PR | build: failed (sem atribuição) | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| PR pronto | 2 | 1 | 3 |
| correção gerada, sem PR | 1 | 0 | 1 |
| **total** | 3 | 1 | 4 |

### Desfecho × especificação

| desfecho | CipherSpec | IvParameterSpecSpec | KeyStoreSpec | total |
|---|---|---|---|---|
| PR pronto | 1 | 1 | 1 | 3 |
| correção gerada, sem PR | 1 | 0 | 0 | 1 |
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
| build ok | 3 | 75.0% | 30.1%–95.4% |
| PR pronto (commit) | 3 | 75.0% | 30.1%–95.4% |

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
| build ok | 2 (66.7%) | 1 (100.0%) |
| PR pronto (commit) | 2 (66.7%) | 1 (100.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | IvParameterSpecSpec (n=1) | KeyStoreSpec (n=1) |
|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| correção proposta | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| solução gerada | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| aplicada na worktree | 2 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| build ok | 1 (50.0%) | 1 (100.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (50.0%) | 1 (100.0%) | 1 (100.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 3 | 0 | 0 | 3 |
| FIX_SUPPORTED | 1 | 0 | 0 | 1 |
| **total** | 4 | 0 | 0 | 4 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 2 |
| non_security | 1 |
| unknown | 1 |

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
| KeyStoreSpec | 1 | 0 | 0 | 1 |
| IvParameterSpecSpec | 1 | 0 | 0 | 1 |
| **total** | 4 | 0 | 0 | 4 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.yogeshpaliyal.keypass.debug_1442 | getKey | KeyStoreSpec | FIX_SUPPORTED | SUCCESS | success | sim | 0 | +1/-2 | Retrieve the secret key directly from the KeyStore |  |
| com.yogeshpaliyal.keypass.debug_1442 | decrypt | IvParameterSpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +109/-11 | Preserve randomized IVs in CryptoManager records |  |
| com.yogeshpaliyal.keypass.debug_1442 | decrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | failed | não | 2 | +51/-11 | Version encryption keys while preserving legacy decryption |  |
| com.yogeshpaliyal.keypass.debug_1442 | encrypt | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +9/-4 | Use AndroidKeyStore explicitly for AES key generation |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.yogeshpaliyal.keypass.debug_1442 | 4 | 4 | 4 | 4 | 4 | 3 | 0 |  |  |  |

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
| IvParameterSpecSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 3 |
| ambiente: processador de anotações | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.yogeshpaliyal.keypass.debug_1442.apk | assembleDebug | success | – | sucesso |
| com.yogeshpaliyal.keypass.debug_1442.apk | :app:assembleFreeDebugAndroidTest | success | – | sucesso |
| com.yogeshpaliyal.keypass.debug_1442.apk | :common:assembleDebugAndroidTest | failed | – | ambiente: processador de anotações |
| com.yogeshpaliyal.keypass.debug_1442.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 4 | 46 | 0 | 0.4 | 0.4 | 0.2 | 0.6 |
