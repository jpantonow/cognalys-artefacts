# Estatísticas — run

Findings: 3. Execuções lidas: run.

## 1. Visão geral

- **Findings:** 3 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 3, mediana 3, máximo 3.
- **Label do monitor:** not-observed 2 (66.7%), sequence 1 (33.3%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| KeyGeneratorSpec | 1 | 33.3% |
| CipherSpec | 1 | 33.3% |
| GCMParameterSpecSpec | 1 | 33.3% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 66.7% | 20.8%–93.9% |
| violação sem impacto de segurança | 1 | 33.3% | 6.1%–79.2% |

Dos 2 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 2 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| PR pronto | resolvido junto com seal | 1 |
| violação sem impacto de segurança | Every IV spec this method builds reaches only decryptions, and androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt encrypts with Cipher.init(ENCRYPT_MODE, key) and no parameter spec, then keeps the IV the cipher returns: the provider generated that IV from its own random source, and the IV reaching the spec is that one, read back for decryption. What the detector's report means: NOT OBSERVED: the runtime monitor tracks the producers a rule requires by object identity within one process, and saw none for this object. No admitted producer was seen (e.g. SecureRandom for an IV, salt or seed; Key.getEncoded() for key bytes). The monitor cannot tell innocent cases -- bytes read back from storage, an IV parsed from the ciphertext, a producer it does not see -- from the defective one: bytes that are constants compiled into the application or derived from constants. Where the bytes come from decides it. | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | sequence | total |
|---|---|---|---|
| PR pronto | 1 | 1 | 2 |
| violação sem impacto de segurança | 1 | 0 | 1 |
| **total** | 2 | 1 | 3 |

### Desfecho × especificação

| desfecho | CipherSpec | GCMParameterSpecSpec | KeyGeneratorSpec | total |
|---|---|---|---|---|
| PR pronto | 1 | 0 | 1 | 2 |
| violação sem impacto de segurança | 0 | 1 | 0 | 1 |
| **total** | 1 | 1 | 1 | 3 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 3 | 100.0% | 43.8%–100.0% |
| analisado pelo LLM | 3 | 100.0% | 43.8%–100.0% |
| violação confirmada | 2 | 66.7% | 20.8%–93.9% |
| correção proposta | 2 | 66.7% | 20.8%–93.9% |
| solução gerada | 2 | 66.7% | 20.8%–93.9% |
| aplicada na worktree | 2 | 66.7% | 20.8%–93.9% |
| build ok | 2 | 66.7% | 20.8%–93.9% |
| PR pronto (commit) | 2 | 66.7% | 20.8%–93.9% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–56.2% |
| PR pronto (revisão) | 2 | 66.7% | 20.8%–93.9% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 3 |

### Funil por label do monitor

| etapa | not-observed (n=2) | sequence (n=1) |
|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (50.0%) | 1 (100.0%) |
| correção proposta | 1 (50.0%) | 1 (100.0%) |
| solução gerada | 1 (50.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (50.0%) | 1 (100.0%) |
| build ok | 1 (50.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (50.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 1 (50.0%) | 1 (100.0%) |

### Funil por especificação

| etapa | CipherSpec (n=1) | GCMParameterSpecSpec (n=1) | KeyGeneratorSpec (n=1) |
|---|---|---|---|
| importado | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| violação confirmada | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| correção proposta | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| solução gerada | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| aplicada na worktree | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| build ok | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (commit) | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| NO_SAFE_FIX | 0 | 0 | 1 | 1 |
| **total** | 2 | 0 | 1 | 3 |

### Impacto de segurança em tempo de execução (só analisados)

| runtime_security_impact | n |
|---|---|
| not_established | 3 |

### O que o LLM tinha para ler × análise

| evidência | analisado | não analisado | total |
|---|---|---|---|
| código-fonte | 3 | 0 | 3 |
| **total** | 3 | 0 | 3 |

### Evidência × violação (só analisados)

| evidência | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| código-fonte | 2 | 0 | 1 | 3 |
| **total** | 2 | 0 | 1 | 3 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| CipherSpec | 1 | 0 | 0 | 1 |
| GCMParameterSpecSpec | 0 | 0 | 1 | 1 |
| KeyGeneratorSpec | 1 | 0 | 0 | 1 |
| **total** | 2 | 0 | 1 | 3 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1 | getOrCreateKey | KeyGeneratorSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +1/-1 | Use a separate key generator for each Keystore tier |  |
| io.github.thatsfguy.meshcore.native.debug_1 | seal | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 1 | +1/-1 | Use a separate key generator for each Keystore tier |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1 | 3 | 3 | 3 | 2 | 2 | 2 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 2 | 1 | 0 | 1 |
| sequence | 1 | 1 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 1 | 1 | 0 | 0 |
| GCMParameterSpecSpec | 1 | 0 | 0 | 1 |
| KeyGeneratorSpec | 1 | 1 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| io.github.thatsfguy.meshcore.native.debug_1.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run | 2 | 14 | 0 | 0.1 | 0.2 | 0.0 | 0.3 |
