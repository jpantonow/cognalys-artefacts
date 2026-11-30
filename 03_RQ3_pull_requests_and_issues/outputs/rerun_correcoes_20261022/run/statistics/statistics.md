# Estatísticas — run

Findings: 11. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 11 em **4 apps** (8 especificações).
- **Findings por app:** mínimo 1, mediana 2, máximo 6.
- **Outcome do pacote:** (vazio) 6 (54.5%), primary 3 (27.3%), undecided 2 (18.2%)
- **Label do monitor:** (vazio) 6 (54.5%), violation 3 (27.3%), not-observed 2 (18.2%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| CipherSpec | 3 | 27.3% |
| KeyStoreSpec | 2 | 18.2% |
| AlgorithmParametersSpec | 1 | 9.1% |
| KeyPairGeneratorSpec | 1 | 9.1% |
| IvParameterSpecSpec | 1 | 9.1% |
| SecretKeySpecSpec | 1 | 9.1% |
| GCMParameterSpecSpec | 1 | 9.1% |
| IvChainJunctionSpec | 1 | 9.1% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 18.2% | 5.1%–47.7% |
| violação confirmada sem correção segura | 1 | 9.1% | 1.6%–37.7% |
| falso positivo reconhecido | 2 | 18.2% | 5.1%–47.7% |
| evidência insuficiente | 6 | 54.5% | 28.0%–78.7% |

### Desfecho × outcome do pacote

| desfecho | (vazio) | primary | undecided | total |
|---|---|---|---|---|
| evidência insuficiente | 4 | 0 | 2 | 6 |
| falso positivo reconhecido | 1 | 1 | 0 | 2 |
| PR pronto | 1 | 1 | 0 | 2 |
| violação confirmada sem correção segura | 0 | 1 | 0 | 1 |
| **total** | 6 | 3 | 2 | 11 |

### Desfecho × label do monitor

| desfecho | (vazio) | not-observed | violation | total |
|---|---|---|---|---|
| evidência insuficiente | 4 | 2 | 0 | 6 |
| falso positivo reconhecido | 1 | 0 | 1 | 2 |
| PR pronto | 1 | 0 | 1 | 2 |
| violação confirmada sem correção segura | 0 | 0 | 1 | 1 |
| **total** | 6 | 2 | 3 | 11 |

### Desfecho × especificação

| desfecho | AlgorithmParametersSpec | CipherSpec | GCMParameterSpecSpec | IvChainJunctionSpec | IvParameterSpecSpec | KeyPairGeneratorSpec | KeyStoreSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|---|---|---|---|
| evidência insuficiente | 0 | 2 | 1 | 0 | 1 | 0 | 1 | 1 | 6 |
| falso positivo reconhecido | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| PR pronto | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 2 |
| violação confirmada sem correção segura | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **total** | 1 | 3 | 1 | 1 | 1 | 1 | 2 | 1 | 11 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 11 | 100.0% | 74.1%–100.0% |
| analisado pelo LLM | 11 | 100.0% | 74.1%–100.0% |
| violação confirmada | 3 | 27.3% | 9.7%–56.6% |
| correção proposta | 2 | 18.2% | 5.1%–47.7% |
| solução gerada | 2 | 18.2% | 5.1%–47.7% |
| aplicada na worktree | 2 | 18.2% | 5.1%–47.7% |
| build ok | 2 | 18.2% | 5.1%–47.7% |
| PR pronto (commit) | 2 | 18.2% | 5.1%–47.7% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 11 |

### Funil por outcome do pacote

| etapa | (vazio) (n=6) | primary (n=3) | undecided (n=2) |
|---|---|---|---|
| importado | 6 (100.0%) | 3 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 6 (100.0%) | 3 (100.0%) | 2 (100.0%) |
| violação confirmada | 1 (16.7%) | 2 (66.7%) | 0 (0.0%) |
| correção proposta | 1 (16.7%) | 1 (33.3%) | 0 (0.0%) |
| solução gerada | 1 (16.7%) | 1 (33.3%) | 0 (0.0%) |
| aplicada na worktree | 1 (16.7%) | 1 (33.3%) | 0 (0.0%) |
| build ok | 1 (16.7%) | 1 (33.3%) | 0 (0.0%) |
| PR pronto (commit) | 1 (16.7%) | 1 (33.3%) | 0 (0.0%) |

### Funil por label do monitor

| etapa | (vazio) (n=6) | not-observed (n=2) | violation (n=3) |
|---|---|---|---|
| importado | 6 (100.0%) | 2 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 6 (100.0%) | 2 (100.0%) | 3 (100.0%) |
| violação confirmada | 1 (16.7%) | 0 (0.0%) | 2 (66.7%) |
| correção proposta | 1 (16.7%) | 0 (0.0%) | 1 (33.3%) |
| solução gerada | 1 (16.7%) | 0 (0.0%) | 1 (33.3%) |
| aplicada na worktree | 1 (16.7%) | 0 (0.0%) | 1 (33.3%) |
| build ok | 1 (16.7%) | 0 (0.0%) | 1 (33.3%) |
| PR pronto (commit) | 1 (16.7%) | 0 (0.0%) | 1 (33.3%) |

### Funil por especificação

| etapa | AlgorithmParametersSpec (n=1) | CipherSpec (n=3) | GCMParameterSpecSpec (n=1) | IvChainJunctionSpec (n=1) | IvParameterSpecSpec (n=1) | KeyPairGeneratorSpec (n=1) | KeyStoreSpec (n=2) | SecretKeySpecSpec (n=1) |
|---|---|---|---|---|---|---|---|---|
| importado | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 0 (0.0%) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 1 (50.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 1 | 2 | 6 | 9 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| **total** | 3 | 2 | 6 | 11 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| unknown | 5 |
| not_established | 4 |
| non_security | 2 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 11 | 0 | 11 |
| **total** | 11 | 0 | 11 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 3 | 2 | 6 | 11 |
| **total** | 3 | 2 | 6 | 11 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| CipherSpec | 1 | 0 | 2 | 3 |
| KeyStoreSpec | 1 | 0 | 1 | 2 |
| SecretKeySpecSpec | 0 | 0 | 1 | 1 |
| AlgorithmParametersSpec | 0 | 1 | 0 | 1 |
| IvChainJunctionSpec | 0 | 1 | 0 | 1 |
| IvParameterSpecSpec | 0 | 0 | 1 | 1 |
| GCMParameterSpecSpec | 0 | 0 | 1 | 1 |
| KeyPairGeneratorSpec | 1 | 0 | 0 | 1 |
| **total** | 3 | 2 | 6 | 11 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| systems.sieber.droid_scep_7 | CertReq | KeyPairGeneratorSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 3 | +161/-3 | Validate RSA key sizes before enrollment |  |
| de.jepfa.yapm.debug_202006 | getAndroidSecretKey | KeyStoreSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +2/-3 | Use KeyStore.getKey to read Android secret keys |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 3 de 4 apps, ≥1 correção proposta: 2 de 4 apps, ≥1 PR pronto: 2 de 4 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| de.jepfa.yapm.debug_202006 | 6 | 6 | 6 | 1 | 1 | 1 | 0 |  |  |  |
| org.fedorahosted.freeotp_48 | 2 | 2 | 2 | 1 | 0 | 0 | 0 |  |  |  |
| io.treehouses.remote_6098 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |  |  |  |
| systems.sieber.droid_scep_7 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × outcome do pacote (só findings analisados)

| outcome do pacote | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| (vazio) | 6 | 1 | 1 | 4 |
| primary | 3 | 2 | 1 | 0 |
| undecided | 2 | 0 | 0 | 2 |

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| (vazio) | 6 | 1 | 1 | 4 |
| not-observed | 2 | 0 | 0 | 2 |
| violation | 3 | 2 | 1 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| AlgorithmParametersSpec | 1 | 0 | 1 | 0 |
| CipherSpec | 3 | 1 | 0 | 2 |
| GCMParameterSpecSpec | 1 | 0 | 0 | 1 |
| IvChainJunctionSpec | 1 | 0 | 1 | 0 |
| IvParameterSpecSpec | 1 | 0 | 0 | 1 |
| KeyPairGeneratorSpec | 1 | 1 | 0 | 0 |
| KeyStoreSpec | 2 | 1 | 0 | 1 |
| SecretKeySpecSpec | 1 | 0 | 0 | 1 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 2 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| de.jepfa.yapm.debug_202006.apk | assembleDebug | success | – | sucesso |
| systems.sieber.droid_scep_7.apk | :app:assembleGoogleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 11 | 56 | 0 | 0.6 | 0.7 | 0.1 | 0.8 |
