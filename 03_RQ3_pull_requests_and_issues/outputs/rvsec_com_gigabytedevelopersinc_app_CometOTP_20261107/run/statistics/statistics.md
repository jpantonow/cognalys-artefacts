# Estatísticas — run

Findings: 5. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 5 em **1 apps** (4 especificações).
- **Findings por app:** mínimo 5, mediana 5, máximo 5.
- **Label do monitor:** not-observed 3 (60.0%), random-key-material 1 (20.0%), reuse-after-final 1 (20.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SecretKeySpecSpec | 2 | 40.0% |
| KeyPairGeneratorSpec | 1 | 20.0% |
| KeyPairSpec | 1 | 20.0% |
| CipherSpec | 1 | 20.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 1 | 20.0% | 3.6%–62.4% |
| violação confirmada sem correção segura | 3 | 60.0% | 23.1%–88.2% |
| falso positivo reconhecido | 1 | 20.0% | 3.6%–62.4% |

Dos 1 PRs prontos, 1 são publicáveis (PR pronto (publicável)) e 0 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação confirmada sem correção segura | No complete edit is established that changes the reported initialization while retaining the AndroidKeyStore alias and generation parameters. The packet identifies no producer that the monitor recognizes as preparing the built KeyGenParameterSpec.; Passing RSAKeyGenParameterSpec directly, or using the integer initialization overload, does not supply the AndroidKeyStore alias, purposes, padding and certificate configuration required by this path. Replacing the Android specification with either would not preserve first use.; Adding RSAKeyGenParameterSpec inside the existing builder would still pass the built KeyGenParameterSpec to the reported call; the packet does not establish that the outer object receives the required preparation. Choosing an explicit RSA size would also change an unknown provider default.; Generating and importing a software RSA pair would change the key-generation security behavior and requires a compatible certificate and import path; the adjudication does not authorize that security-relevant change.; Returning KeyStore.PrivateKeyEntry and updating the KeyPair consumers could remove the joined constructor call, but it would leave the reported initialization unchanged. An isolated rewrite is therefore not an atomic repair of both findings. | 1 |
| violação confirmada sem correção segura | analisado junto com loadOrGenerateAsymmetricKeyPair; No complete edit is established that changes the reported initialization while retaining the AndroidKeyStore alias and generation parameters. The packet identifies no producer that the monitor recognizes as preparing the built KeyGenParameterSpec.; Passing RSAKeyGenParameterSpec directly, or using the integer initialization overload, does not supply the AndroidKeyStore alias, purposes, padding and certificate configuration required by this path. Replacing the Android specification with either would not preserve first use.; Adding RSAKeyGenParameterSpec inside the existing builder would still pass the built KeyGenParameterSpec to the reported call; the packet does not establish that the outer object receives the required preparation. Choosing an explicit RSA size would also change an unknown provider default.; Generating and importing a software RSA pair would change the key-generation security behavior and requires a compatible certificate and import path; the adjudication does not authorize that security-relevant change.; Returning KeyStore.PrivateKeyEntry and updating the KeyPair consumers could remove the joined constructor call, but it would leave the reported initialization unchanged. An isolated rewrite is therefore not an atomic repair of both findings. | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | random-key-material | reuse-after-final | total |
|---|---|---|---|---|
| violação confirmada sem correção segura | 3 | 0 | 0 | 3 |
| PR pronto | 0 | 0 | 1 | 1 |
| falso positivo reconhecido | 0 | 1 | 0 | 1 |
| **total** | 3 | 1 | 1 | 5 |

### Desfecho × especificação

| desfecho | CipherSpec | KeyPairGeneratorSpec | KeyPairSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|---|
| violação confirmada sem correção segura | 0 | 1 | 1 | 1 | 3 |
| PR pronto | 1 | 0 | 0 | 0 | 1 |
| falso positivo reconhecido | 0 | 0 | 0 | 1 | 1 |
| **total** | 1 | 1 | 1 | 2 | 5 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 5 | 100.0% | 56.6%–100.0% |
| analisado pelo LLM | 5 | 100.0% | 56.6%–100.0% |
| violação confirmada | 4 | 80.0% | 37.6%–96.4% |
| correção proposta | 1 | 20.0% | 3.6%–62.4% |
| solução gerada | 1 | 20.0% | 3.6%–62.4% |
| aplicada na worktree | 1 | 20.0% | 3.6%–62.4% |
| build ok | 1 | 20.0% | 3.6%–62.4% |
| PR pronto (commit) | 1 | 20.0% | 3.6%–62.4% |
| PR pronto (publicável) | 1 | 20.0% | 3.6%–62.4% |
| PR pronto (revisão) | 0 | 0.0% | 0.0%–43.4% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 5 |

### Funil por label do monitor

| etapa | not-observed (n=3) | random-key-material (n=1) | reuse-after-final (n=1) |
|---|---|---|---|
| importado | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 3 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 3 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| correção proposta | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| solução gerada | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| build ok | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

### Funil por especificação

| etapa | CipherSpec (n=1) | KeyPairGeneratorSpec (n=1) | KeyPairSpec (n=1) | SecretKeySpecSpec (n=2) |
|---|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (50.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (publicável) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 3 | 1 | 0 | 4 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 1 | 0 | 0 | 1 |
| **total** | 4 | 1 | 0 | 5 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 5 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 5 | 0 | 5 |
| **total** | 5 | 0 | 5 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 4 | 1 | 0 | 5 |
| **total** | 4 | 1 | 0 | 5 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SecretKeySpecSpec | 1 | 1 | 0 | 2 |
| KeyPairGeneratorSpec | 1 | 0 | 0 | 1 |
| CipherSpec | 1 | 0 | 0 | 1 |
| KeyPairSpec | 1 | 0 | 0 | 1 |
| **total** | 4 | 1 | 0 | 5 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| com.gigabytedevelopersinc.app.CometOTP.debug_1 | unwrap | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +8/-7 | Create a fresh Cipher for each key operation |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| com.gigabytedevelopersinc.app.CometOTP.debug_1 | 5 | 5 | 5 | 4 | 1 | 1 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 3 | 3 | 0 | 0 |
| random-key-material | 1 | 0 | 1 | 0 |
| reuse-after-final | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| KeyPairGeneratorSpec | 1 | 1 | 0 | 0 |
| KeyPairSpec | 1 | 1 | 0 | 0 |
| SecretKeySpecSpec | 2 | 1 | 1 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| com.gigabytedevelopersinc.app.CometOTP.debug_1.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 4 | 32 | 0 | 0.3 | 0.3 | 0.0 | 0.4 |
