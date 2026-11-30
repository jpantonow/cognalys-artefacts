# Estatísticas — run

Findings: 5. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 5 em **2 apps** (3 especificações).
- **Findings por app:** mínimo 2, mediana 3, máximo 3.
- **Origem do código:** app 3 (60.0%), library 2 (40.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| MessageDigestSpec | 3 | 60.0% |
| TrustManagerFactorySpec | 1 | 20.0% |
| SSLContextSpec | 1 | 20.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 20.0% | 3.6%–62.4% |
| issue para o mantenedor do app | 2 | 40.0% | 11.8%–76.9% |
| issue para a biblioteca | 1 | 20.0% | 3.6%–62.4% |
| falso positivo reconhecido | 1 | 20.0% | 3.6%–62.4% |

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| issue para a biblioteca | lysine-dev/okhttp | 1 |
| issue para o mantenedor do app | ounben/AMARadio | 1 |
| issue para o mantenedor do app | VREMSoftwareDevelopment/WifiAnalyzer | 1 |

### Desfecho × origem

| desfecho | app | library | total |
|---|---|---|---|
| issue para o mantenedor do app | 2 | 0 | 2 |
| issue para a biblioteca | 0 | 1 | 1 |
| falso positivo reconhecido | 0 | 1 | 1 |
| PR pronto | 1 | 0 | 1 |
| **total** | 3 | 2 | 5 |

### Desfecho × especificação

| desfecho | MessageDigestSpec | SSLContextSpec | TrustManagerFactorySpec | total |
|---|---|---|---|---|
| issue para o mantenedor do app | 2 | 0 | 0 | 2 |
| issue para a biblioteca | 0 | 0 | 1 | 1 |
| falso positivo reconhecido | 0 | 1 | 0 | 1 |
| PR pronto | 1 | 0 | 0 | 1 |
| **total** | 3 | 1 | 1 | 5 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 5 | 100.0% | 56.6%–100.0% |
| analisado pelo LLM | 5 | 100.0% | 56.6%–100.0% |
| violação confirmada | 3 | 60.0% | 23.1%–88.2% |
| correção proposta | 1 | 20.0% | 3.6%–62.4% |
| solução gerada | 1 | 20.0% | 3.6%–62.4% |
| aplicada na worktree | 1 | 20.0% | 3.6%–62.4% |
| build ok | 1 | 20.0% | 3.6%–62.4% |
| PR pronto (commit) | 1 | 20.0% | 3.6%–62.4% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |
| external_dependency_candidate | 2 |

### Funil por origem

| etapa | app (n=3) | library (n=2) |
|---|---|---|
| importado | 3 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 2 (100.0%) |
| violação confirmada | 2 (66.7%) | 1 (50.0%) |
| correção proposta | 1 (33.3%) | 0 (0.0%) |
| solução gerada | 1 (33.3%) | 0 (0.0%) |
| aplicada na worktree | 1 (33.3%) | 0 (0.0%) |
| build ok | 1 (33.3%) | 0 (0.0%) |
| PR pronto (commit) | 1 (33.3%) | 0 (0.0%) |

### Funil por especificação

| etapa | MessageDigestSpec (n=3) | SSLContextSpec (n=1) | TrustManagerFactorySpec (n=1) |
|---|---|---|---|
| importado | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 2 (66.7%) | 0 (0.0%) | 1 (100.0%) |
| correção proposta | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 2 | 2 | 0 | 4 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 3 | 2 | 0 | 5 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 4 |
| non_security | 1 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 3 | 0 | 3 |
| bytecode (cache do Gradle) | 2 | 0 | 2 |
| **total** | 5 | 0 | 5 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 2 | 1 | 0 | 3 |
| bytecode (cache do Gradle) | 1 | 1 | 0 | 2 |
| **total** | 3 | 2 | 0 | 5 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MessageDigestSpec | 2 | 1 | 0 | 3 |
| TrustManagerFactorySpec | 1 | 0 | 0 | 1 |
| SSLContextSpec | 0 | 1 | 0 | 1 |
| **total** | 3 | 2 | 0 | 5 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.vrem.wifianalyzer.debug_72 | calculateGraphType | MessageDigestSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +3/-13 | Return the fallback graph type without MD5 |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

### Candidatos a issue

| app | método | spec | destino | repositório | tipo |
|---|---|---|---|---|---|
| com.ounben.amaradio.debug_159 | platformTrustManager | TrustManagerFactorySpec | biblioteca | lysine-dev/okhttp | no_safe_fix |
| com.ounben.amaradio.debug_159 | md5 | MessageDigestSpec | app | ounben/AMARadio | no_safe_fix |
| com.vrem.wifianalyzer.debug_72 | calculateChildType | MessageDigestSpec | app | VREMSoftwareDevelopment/WifiAnalyzer | collateral_constraint_violation |

## 6. Apps

≥1 confirmado: 2 de 2 apps, ≥1 issue: 2 de 2 apps, ≥1 correção proposta: 1 de 2 apps, ≥1 PR pronto: 1 de 2 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.ounben.amaradio.debug_159 | 3 | 1 | 3 | 2 | 0 | 0 | 2 |  |  |  |
| com.vrem.wifianalyzer.debug_72 | 2 | 2 | 2 | 1 | 1 | 1 | 1 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × origem (só findings analisados)

| origem | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| app | 3 | 2 | 1 | 0 |
| library | 2 | 1 | 1 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| MessageDigestSpec | 3 | 2 | 1 | 0 |
| SSLContextSpec | 1 | 0 | 1 | 0 |
| TrustManagerFactorySpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.vrem.wifianalyzer.debug_72.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 5 | 28 | 0 | 0.3 | 0.5 | 0.1 | 0.6 |
