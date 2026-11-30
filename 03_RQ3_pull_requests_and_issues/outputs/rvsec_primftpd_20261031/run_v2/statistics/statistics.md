# Estatísticas — run_v2

Findings: 5. Execuções lidas: run_v2.

## 1. Visão geral

- **Findings:** 5 em **1 apps** (3 especificações).
- **Findings por app:** mínimo 5, mediana 5, máximo 5.
- **Label do monitor:** violation 4 (80.0%), not-observed 1 (20.0%)

### Findings por especificação

| especificação | n | % |
|---|---|---|
| SecretKeySpecSpec | 2 | 40.0% |
| CipherSpec | 2 | 40.0% |
| IvParameterSpecSpec | 1 | 20.0% |

## 2. Desfecho de cada finding

Cada finding aparece em exatamente uma linha: a etapa mais avançada que alcançou ou o motivo de ter parado.

| desfecho | n | % | IC 95% (Wilson) |
|---|---|---|---|
| PR pronto | 2 | 40.0% | 11.8%–76.9% |
| violação confirmada sem correção segura | 3 | 60.0% | 23.1%–88.2% |

Dos 2 PRs prontos, 0 são publicáveis (PR pronto (publicável)) e 2 ficam para revisão (PR pronto (revisão)); todos exigem a aprovação explícita do finding.

Os 2 PRs prontos tocam 1 métodos distintos: findings de specs diferentes no mesmo método geram patches que se sobrepõem e devem ser revisados juntos.

### Detalhe dos desfechos

| desfecho | detalhe | n |
|---|---|---|
| violação confirmada sem correção segura | analisado junto com init; BaseCipher.init: substituting AES for DESede at SecretKeySpec would mismatch the negotiated cipher and key; rejecting DESede would break legacy paths whose removal is not authorized. Replacing SecretKeySpec with another DESede key API would leave the rejected cipher in use rather than coordinate cipher selection. [C1, C6]; Cipher selection and negotiation: a coordinated replacement for DESede and AES-CBC cannot be specified from the supplied files. The responsible factories and paths are unidentified, and candidate negotiation sources such as SshBuilder and AbstractSession lack exact source in the manifest. Editing an unrelated available file would not change the reported calls. [C1, C6]; BaseCipher.init transformation: replacing AES/CBC/NoPadding locally would change the negotiated wire cipher without a corresponding peer change. A coordinated replacement is subject to the unidentified-path and compatibility constraints above. [C6]; BaseCipher.init IV handling: a locally randomized IV would not match the peer's SSH-derived IV, and the supplied evidence does not identify the IV producer or establish defective derivation. No checker-visible, protocol-compatible IV edit can be specified; leave that call unchanged. [C3] | 2 |
| violação confirmada sem correção segura | BaseCipher.init: substituting AES for DESede at SecretKeySpec would mismatch the negotiated cipher and key; rejecting DESede would break legacy paths whose removal is not authorized. Replacing SecretKeySpec with another DESede key API would leave the rejected cipher in use rather than coordinate cipher selection. [C1, C6]; Cipher selection and negotiation: a coordinated replacement for DESede and AES-CBC cannot be specified from the supplied files. The responsible factories and paths are unidentified, and candidate negotiation sources such as SshBuilder and AbstractSession lack exact source in the manifest. Editing an unrelated available file would not change the reported calls. [C1, C6]; BaseCipher.init transformation: replacing AES/CBC/NoPadding locally would change the negotiated wire cipher without a corresponding peer change. A coordinated replacement is subject to the unidentified-path and compatibility constraints above. [C6]; BaseCipher.init IV handling: a locally randomized IV would not match the peer's SSH-derived IV, and the supplied evidence does not identify the IV producer or establish defective derivation. No checker-visible, protocol-compatible IV edit can be specified; leave that call unchanged. [C3] | 1 |
| PR pronto | resolvido junto com init | 1 |

### Desfecho × label do monitor

| desfecho | not-observed | violation | total |
|---|---|---|---|
| violação confirmada sem correção segura | 1 | 2 | 3 |
| PR pronto | 0 | 2 | 2 |
| **total** | 1 | 4 | 5 |

### Desfecho × especificação

| desfecho | CipherSpec | IvParameterSpecSpec | SecretKeySpecSpec | total |
|---|---|---|---|---|
| violação confirmada sem correção segura | 1 | 1 | 1 | 3 |
| PR pronto | 1 | 0 | 1 | 2 |
| **total** | 2 | 1 | 2 | 5 |

## 3. Funil

### Funil geral

| etapa | n | % dos importados | IC 95% (Wilson) |
|---|---|---|---|
| importado | 5 | 100.0% | 56.6%–100.0% |
| analisado pelo LLM | 5 | 100.0% | 56.6%–100.0% |
| violação confirmada | 5 | 100.0% | 56.6%–100.0% |
| correção proposta | 2 | 40.0% | 11.8%–76.9% |
| solução gerada | 2 | 40.0% | 11.8%–76.9% |
| aplicada na worktree | 2 | 40.0% | 11.8%–76.9% |
| build ok | 2 | 40.0% | 11.8%–76.9% |
| PR pronto (commit) | 2 | 40.0% | 11.8%–76.9% |
| PR pronto (publicável) | 0 | 0.0% | 0.0%–43.4% |
| PR pronto (revisão) | 2 | 40.0% | 11.8%–76.9% |

### Disponibilidade de código (extração)

Não é etapa do funil: um finding de biblioteca pode ser analisado a partir de bytecode e dependências sem código no checkout.

| extraction_status | n |
|---|---|
| success | 5 |

### Funil por label do monitor

| etapa | not-observed (n=1) | violation (n=4) |
|---|---|---|
| importado | 1 (100.0%) | 4 (100.0%) |
| analisado pelo LLM | 1 (100.0%) | 4 (100.0%) |
| violação confirmada | 1 (100.0%) | 4 (100.0%) |
| correção proposta | 0 (0.0%) | 2 (50.0%) |
| solução gerada | 0 (0.0%) | 2 (50.0%) |
| aplicada na worktree | 0 (0.0%) | 2 (50.0%) |
| build ok | 0 (0.0%) | 2 (50.0%) |
| PR pronto (commit) | 0 (0.0%) | 2 (50.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 0 (0.0%) | 2 (50.0%) |

### Funil por especificação

| etapa | CipherSpec (n=2) | IvParameterSpecSpec (n=1) | SecretKeySpecSpec (n=2) |
|---|---|---|---|
| importado | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| analisado pelo LLM | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| violação confirmada | 2 (100.0%) | 1 (100.0%) | 2 (100.0%) |
| correção proposta | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| solução gerada | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| aplicada na worktree | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| build ok | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| PR pronto (commit) | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| PR pronto (publicável) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| PR pronto (revisão) | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |

## 4. Decisões do LLM

### Decisão do LLM × violação do detector

`detector_violation`: *confirmed* = o relato se confirma no código; *not_confirmed* = falso positivo; *unknown* = a evidência não decide.

| decisão | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| NO_SAFE_FIX | 3 | 0 | 0 | 3 |
| MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | 2 | 0 | 0 | 2 |
| **total** | 5 | 0 | 0 | 5 |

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
| código-fonte | 5 | 0 | 0 | 5 |
| **total** | 5 | 0 | 0 | 5 |

### Especificação × violação (só analisados)

| especificação | confirmed | not_confirmed | unknown | total |
|---|---|---|---|---|
| SecretKeySpecSpec | 2 | 0 | 0 | 2 |
| CipherSpec | 2 | 0 | 0 | 2 |
| IvParameterSpecSpec | 1 | 0 | 0 | 1 |
| **total** | 5 | 0 | 0 | 5 |

## 5. Correções, PRs e issues

### Correções geradas

| app | método | spec | decisão | aplicação | build | PR pronto | arquivos | linhas | título | avaliação manual |
|---|---|---|---|---|---|---|---|---|---|---|
| org.primftpd.debug_71 | init | SecretKeySpecSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +3/-20 | Remove RC4 from default ciphers and reject initialization |  |
| org.primftpd.debug_71 | init | CipherSpec | MULTI_FILE_FIX_PROPOSED_FOR_REVIEW | SUCCESS | success | sim | 2 | +3/-20 | Remove RC4 from default ciphers and reject initialization |  |

*Avaliação manual dos PRs: acrescente a coluna `pr_quality` (correto / cosmético / prejudicial) ao arquivo de --annotations.*

## 6. Apps

≥1 confirmado: 1 de 1 apps, ≥1 correção proposta: 1 de 1 apps, ≥1 PR pronto: 1 de 1 apps

| app | findings | do app | analisados | confirmados | correção proposta | PR pronto | issues | categoria | MB | instalações |
|---|---|---|---|---|---|---|---|---|---|---|
| org.primftpd.debug_71 | 5 | 5 | 5 | 5 | 2 | 2 | 0 |  |  |  |

## 7. Decisão do pipeline × rótulos

### detector_violation × label do monitor (só findings analisados)

| label do monitor | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| not-observed | 1 | 1 | 0 | 0 |
| violation | 4 | 4 | 0 | 0 |

### detector_violation × especificação (só findings analisados)

| especificação | n | confirmed | not_confirmed | unknown |
|---|---|---|---|---|
| CipherSpec | 2 | 2 | 0 | 0 |
| IvParameterSpecSpec | 1 | 1 | 0 | 0 |
| SecretKeySpecSpec | 2 | 2 | 0 | 0 |

*Concordância com o veredito humano: forneça --annotations (colunas apk, class, method, spec, verdict com R/W/F/E).*

## 9. Builds

### Builds de validação

| causa | n |
|---|---|
| sucesso | 1 |

| app | tarefa | status | atribuição | causa |
|---|---|---|---|---|
| org.primftpd.debug_71.apk | assembleDebug | success | – | sucesso |

## 10. Custo

| execução | findings | chamadas LLM | falhas | h de modelo | h etapa llm | h validação | h total |
|---|---|---|---|---|---|---|---|
| run_v2 | 2 | 23 | 0 | 0.4 | 0.4 | 0.0 | 0.4 |
