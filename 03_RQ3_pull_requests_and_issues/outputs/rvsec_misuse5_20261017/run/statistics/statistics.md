# Estatísticas — run

Findings: 13. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 13 em **2 apps** (6 especificações).
- **Findings por app:** mínimo 4, mediana 9, máximo 9.
- **Origem do código:** library 9 (69.2%), app 4 (30.8%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 4 | 30.8% |
| TrustManagerFactorySpec | 3 | 23.1% |
| SSLContextSpec | 3 | 23.1% |
| KeyManagerFactorySpec | 1 | 7.7% |
| SSLEngineSpec | 1 | 7.7% |
| SignatureSpec | 1 | 7.7% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 7.7% | 1.4%–33.3% |
| issue para o mantenedor do app | 2 | 15.4% | 4.3%–42.2% |
| issue para a biblioteca | 2 | 15.4% | 4.3%–42.2% |
| falso positivo reconhecido | 3 | 23.1% | 8.2%–50.3% |
| evidência insuficiente | 5 | 38.5% | 17.7%–64.5% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para o mantenedor do app | AntennaPod/AntennaPod | 2 |
| issue para a biblioteca | square/okhttp | 1 |
| issue para a biblioteca | google/conscrypt | 1 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| evidência insuficiente | 0 | 5 | 5 |
| falso positivo reconhecido | 1 | 2 | 3 |
| issue para o mantenedor do app | 2 | 0 | 2 |
| issue para a biblioteca | 0 | 2 | 2 |
| PR pronto | 1 | 0 | 1 |
| **total** | 4 | 9 | 13 |

### Desfecho × especificação

| desfecho | KeyManagerFactorySpec | MessageDigestSpec | SSLContextSpec | SSLEngineSpec | SignatureSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|---|---|---|
| evidência insuficiente | 1 | 2 | 0 | 1 | 0 | 1 | 5 |
| falso positivo reconhecido | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| issue para o mantenedor do app | 0 | 1 | 0 | 0 | 0 | 1 | 2 |
| issue para a biblioteca | 0 | 0 | 0 | 0 | 1 | 1 | 2 |
| PR pronto | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| **total** | 1 | 4 | 3 | 1 | 1 | 3 | 13 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 13 | 100.0% | 77.2%–100.0% |
| analisado pelo LLM | 13 | 100.0% | 77.2%–100.0% |
| violação confirmada | 5 | 38.5% | 17.7%–64.5% |
| correção proposta | 1 | 7.7% | 1.4%–33.3% |
| solução gerada | 1 | 7.7% | 1.4%–33.3% |
| aplicada na worktree | 1 | 7.7% | 1.4%–33.3% |
| build ok | 1 | 7.7% | 1.4%–33.3% |
| PR pronto (commit) | 1 | 7.7% | 1.4%–33.3% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| external_dependency_candidate | 9 |
| success | 4 |

### Funil por origem

| etapa | app (n=4) | library (n=9) |
|---|---|---|
| importado | 4 (100.0%) | 9 (100.0%) |
| analisado pelo LLM | 4 (100.0%) | 9 (100.0%) |
| violação confirmada | 3 (75.0%) | 2 (22.2%) |
| correção proposta | 1 (25.0%) | 0 (0.0%) |
| solução gerada | 1 (25.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (25.0%) | 0 (0.0%) |
| build ok | 1 (25.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (25.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | KeyManagerFactorySpec (n=1) | MessageDigestSpec (n=4) | SSLContextSpec (n=3) | SSLEngineSpec (n=1) | SignatureSpec (n=1) | TrustManagerFactorySpec (n=3) |
|---|---|---|---|---|---|---|
| importado | 1 (100.0%) | 4 (100.0%) | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) | 3 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 4 (100.0%) | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) | 3 (100.0%) |
| violação confirmada | 0 (0.0%) | 2 (50.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) | 2 (66.7%) |
| correção proposta | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 3 | 3 | 5 | 11 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX | 1 | 0 | 0 | 1 |
| **total** | 5 | 3 | 5 | 13 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 6 |
| unknown | 4 |
| non_security | 2 |
| confirmed | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| bytecode (cache do Gradle) | 9 | 0 | 9 |
| código-fonte | 4 | 0 | 4 |
| **total** | 13 | 0 | 13 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| bytecode (cache do Gradle) | 2 | 2 | 5 | 9 |
| código-fonte | 3 | 1 | 0 | 4 |
| **total** | 5 | 3 | 5 | 13 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 2 | 0 | 2 | 4 |
| SSLContextSpec | 0 | 3 | 0 | 3 |
| TrustManagerFactorySpec | 2 | 0 | 1 | 3 |
| SignatureSpec | 1 | 0 | 0 | 1 |
| SSLEngineSpec | 0 | 0 | 1 | 1 |
| KeyManagerFactorySpec | 0 | 0 | 1 | 1 |
| **total** | 5 | 3 | 5 | 13 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.idunnololz.summit.fdroid.debug_355 | md5 | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success_app_module_only | sim | 1 | +3/-3 | Use SHA-256 for disk cache keys |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| de.danoeh.antennapod.debug_3120395 | getSystemTrustManager | TrustManagerFactorySpec | app | AntennaPod/AntennaPod | no_safe_fix |
| de.danoeh.antennapod.debug_3120395 | platformTrustManager | TrustManagerFactorySpec | biblioteca | square/okhttp | no_safe_fix |
| de.danoeh.antennapod.debug_3120395 | verifyInternal | SignatureSpec | biblioteca | google/conscrypt | no_safe_fix |
| de.danoeh.antennapod.debug_3120395 | sha1 | MessageDigestSpec | app | AntennaPod/AntennaPod | no_safe_fix |

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 issue: 1 de 2 apps, ≥1 correção proposta: 1 de 2 apps, ≥1 PR pronto: 1 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| de.danoeh.antennapod.debug_3120395 | 9 | 3 | 9 | 4 | 0 | 0 | 4 |  |  |  |
| com.idunnololz.summit.fdroid.debug_355 | 4 | 1 | 4 | 1 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 4 | 3 | 1 | 0 |
| library | 9 | 2 | 2 | 5 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| KeyManagerFactorySpec | 1 | 0 | 0 | 1 |
| MessageDigestSpec | 4 | 2 | 0 | 2 |
| SSLContextSpec | 3 | 0 | 3 | 0 |
| SSLEngineSpec | 1 | 0 | 0 | 1 |
| SignatureSpec | 1 | 1 | 0 | 0 |
| TrustManagerFactorySpec | 3 | 2 | 0 | 1 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.idunnololz.summit.fdroid.debug_355.apk | :app:compileDefaultDebugSources | success_app_module_only | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 13 | 60 | 0 | 0.6 | 1.7 | 1.0 | 3.1 |
