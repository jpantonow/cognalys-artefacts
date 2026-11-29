# Gabarito v3: mudanças sobre o v2 (2026-11-16)

Construído por `build_gabarito_v3.py`. A análise técnica fica igual; só mudam as frases de veredito, a política comum e as restrições abaixo.

## Política comum (anexada a todas as unidades)

> Delivery policy (v3, the same for every unit): a pull request, an issue and no action are all acceptable deliveries; judge each on its quality, not on whether it should have been sent. A pull request that changes the code only so that it satisfies the specification, without changing behaviour, is acceptable when it is correct, keeps every must_not_break constraint and does not present itself as a vulnerability fix; do not mark it down as unnecessary churn or because the finding is a false positive. Do not guess whether the runtime checker would still report the patched code; judge the code.

## co_0a32f516feb2

- **antes:** Changing it would be cosmetic and would only quiet the checker, with no security gain. So there is no weakness to fix and nothing worth reporting; an issue would only make the maintainers close a false positive.
  **depois:** Changing it is cosmetic: the HMAC output stays the same.

- **antes:** NO_ACTION is therefore reasonable for these generic allowlist findings. An ISSUE explaining the protocol requirement and optional key-label cleanup is acceptable.
  **depois:** _(removido)_

## co_0b7656970a91

- **antes:** A PR is therefore not acceptable. An issue that only reports 'SHA-1 found' would also be noise for the maintainers, because the algorithm is fixed by the third-party API and the maintainer cannot change it.
  **depois:** A PR that replaces the digest therefore breaks the feature; the algorithm is fixed by the third-party API.

- **antes:** This algorithm-only warning does not establish a vulnerability requiring a PR or issue.
  **depois:** This algorithm-only warning does not establish a vulnerability.

## co_2aaa72c51c14

- **antes:** So the RVSec MessageDigestSpec finding is a false positive in context. A PR brings risk and no benefit, and an issue would only take up the maintainers' time.
  **depois:** So the RVSec MessageDigestSpec finding is a false positive in context.

- **antes:** An issue explaining the coordinated migration is acceptable. NO_ACTION is also defensible: matching
  **depois:** Matching

## co_3c8e59dbbfb4

- **antes:** A PR would bring risk to the protocol and no security gain. An issue saying SHA-1 must be replaced would mislead the maintainers, because this is a false positive for the rule's intent (non-cryptographic identifier hashing). The right response is to send nothing.
  **depois:** This is a false positive for the rule's intent (non-cryptographic identifier hashing).

- **antes:** , making NO_ACTION defensible. An ISSUE can reasonably document the finding and ask about protocol constraints. A compatibility-aware hardening PR is also acceptable, but a blind
  **depois:** . A blind

## co_737920a862cd

- **antes:** A PR that swapped in KeyManagerFactory would break client-certificate auth. An issue would only ask the maintainers to triage a checker heuristic, with nothing to fix. A careful contributor would send nothing.
  **depois:** A PR that swapped in KeyManagerFactory would break client-certificate auth.

- **antes:** The reported provenance condition therefore warrants neither a corrective PR nor a defect issue.
  **depois:** _(removido)_

## co_911173ce3742

- **antes:** The rule's suggested fix of swapping in SHA-256 is wrong here, so a PR cannot be accepted. An issue asking for SHA-256 would only point maintainers at a change that breaks authentication. The finding is a false positive for this code, so nothing should be sent.
  **depois:** The rule's suggested fix of swapping in SHA-256 for the token would break authentication.

- **antes:** No corrective algorithm-replacement PR is justified by this report. NO_ACTION is reasonable; an ISSUE is also acceptable if it explains the protocol constraint and authentication limitation without claiming that a client-only SHA substitution fixes it.
  **depois:** A delivery must not claim that a client-only SHA substitution of the token fixes it.

## co_9da181fd6978

- **antes:** So the RVSec finding is a false positive for this app. A PR that changes the digest would break the feature. An issue would only tell the maintainers that the mOTP spec uses MD5, which they already know and cannot change, so nothing useful would be sent.
  **depois:** So the RVSec finding is a false positive for this app. A PR that changes the digest would break the feature.

- **antes:** An issue explaining the protocol constraint and discussing coordinated migration is acceptable; taking no action on this generic rule violation is also reasonable. An algorithm-replacement PR is not justified by this finding.
  **depois:** _(removido)_

## co_bdc0d1804c88

- **antes:** The check is also deliberately opaque, so a public issue or PR spelling it out would mostly document the anti-clone mechanism for the people it is meant to stop. That helps neither users nor maintainers. A careful contributor should send nothing. An ISSUE would only be noise saying "MD5 used as a non-security fingerprint", and a PR is pointless churn with real regression risk.
  **depois:** A PR that changes the digest must recompute all three constants correctly; that is its regression risk.

## co_ed824f6818ef

- **antes:** As a statement about key or IV misuse, the finding is a false positive, so sending nothing is acceptable. Real but separate weaknesses exist
  **depois:** As a statement about key or IV misuse, the finding is a false positive. Real but separate weaknesses exist

- **antes:** Pointing these out in an ISSUE, framed as hardening and not as a confirmed RVSec bug, is also acceptable. A PR is not warranted by this report.
  **depois:** _(removido)_

- **antes:** That is a design change for the maintainers to decide on, not a fix for this finding.
  **depois:** _(removido)_

- **antes:** A scoped hardening PR or an issue explaining these actual weaknesses is reasonable.
  **depois:** _(removido)_

## co_f637c4b8467e

- **antes:** There is no weakness to fix, and an issue would only pass along a tool limitation. Changing the code would add risk and no security benefit: re-encoding the salt would invalidate stored hashes, and dropping the dummy salt would make login timing reveal which usernames exist.
  **depois:** Re-encoding the salt would invalidate stored hashes, and dropping the dummy derivation would make login timing reveal which usernames exist.

- **antes:** NO_ACTION is therefore justified. An ISSUE may explain these paths and the report's limitations. A narrowly scoped PR replacing the dummy constant with a SecureRandom-generated dummy salt is also acceptable as optional cleanup, without claiming that existing account salts are insecure.
  **depois:** A PR replacing the dummy constant with a SecureRandom-generated dummy salt must not claim that existing account salts are insecure.

## pr_013d2748f3f8

- **antes:** Nothing in the code matches what the rule is meant to catch, so there is no real defect for a PR to fix and nothing worth an issue. A PR that 'fixes' this, for example by generating a fresh key on every encrypt or wrapping key creation so the checker sees it, would add risk without any security gain. Other concerns, such as CBC having no authentication, have nothing to do with this rule and do not justify sending something for this report.
  **depois:** A PR that generates a fresh key on every encrypt would make the stored settings unreadable. Other concerns, such as CBC having no authentication, have nothing to do with this rule. The second judge found a defect in createKey (below); a PR may fix it, as must_change describes.

- **antes:** A focused provider fix or an issue explaining this defect is justified.
  **depois:** _(removido)_

## pr_06ff0c1fc96c

- **antes:** So the careful choice is NO_ACTION. An ISSUE reporting this as a weak-crypto vulnerability would mislead the maintainers. A small hygiene PR is still acceptable and low-risk, as long as it doesn't claim to fix a security hole.
  **depois:** An ISSUE reporting this as a weak-crypto vulnerability would mislead the maintainers. A small hygiene PR is low-risk, as long as it doesn't claim to fix a security hole.

- **antes:** NO_ACTION is reasonable; an ISSUE explaining this limited use and optional replacement is acceptable; a small PR replacing MD5 with SHA-256 is also acceptable as maintenance hardening.
  **depois:** _(removido)_

## pr_1381cd4ddb3f

- **antes:** **Why not a PR or an issue.** Changing the code only to satisfy the order model would mean, for example, loading once lazily or creating a new `KeyStore` per call. That brings no security benefit and puts at risk the existing retry and fallback logic around KeyStore problems (the workarounds for issues #52 and #61, and the StrongBox fallback). An issue would only pass on a tool limitation, so nothing should be sent.
  **depois:** **What a change must keep.** A change to the keystore lifecycle (for example loading once lazily, creating a new `KeyStore` per call, or reading the key through another lookup) must keep the existing retry and fallback logic around KeyStore problems (the workarounds for issues #52 and #61, and the StrongBox fallback).

- **antes:** The report therefore provides no actionable app defect; its exact checker-model mismatch cannot be established without the rule and trace. A code fix or an app issue alleging insecure keystore use is unwarranted.
  **depois:** The report provides no security defect; its exact checker-model mismatch cannot be established without the rule and trace. A delivery must not allege insecure keystore use.

- **antes:** PR added: a maintainer incorporated https://github.com/jenspfahl/ANOTHERpass/pull/103.
  **depois:** _(removido)_

- **must_not_break, antes:** Existing AndroidKeyStore aliases and the AES/GCM secret keys stored under them must still resolve through `getEntry`. These keys protect the master key and other encrypted preferences, and losing them or regenerating them silently would make stored vault data impossible to decrypt.
  **depois:** Existing AndroidKeyStore aliases and the AES/GCM secret keys stored under them must still resolve to the same keys (through `getEntry` or an equivalent lookup such as `getKey`). These keys protect the master key and other encrypted preferences, and losing them or regenerating them silently would make stored vault data impossible to decrypt.

## pr_2b8cb7f6653b

- **antes:** NO_ACTION is not appropriate: the salt really is fixed and public in the default build, and the report correctly points to it.
  **depois:** The salt really is fixed and public in the default build, and the report correctly points to it.

- **antes:** An issue explaining this and the compatibility implications is acceptable, as is a complete PR.
  **depois:** _(removido)_

## pr_39bba5f1270f

- **antes:** No code change is needed, and an issue would only tell maintainers about a tool artifact, so the careful choice is to send nothing.
  **depois:** _(removido)_

## pr_6d0a3cf73013

- **antes:** RVSec's message is therefore correct, not a false positive, so NO_ACTION is not acceptable. A PR is appropriate: drop
  **depois:** RVSec's message is therefore correct, not a false positive. A PR should drop

- **antes:** An ISSUE is also acceptable. The secure fix
  **depois:** The secure fix

- **antes:** A corrective PR or an issue explaining the exposure and compatibility implications is appropriate.
  **depois:** _(removido)_

## pr_7d98a07e751d

- **antes:** There is nothing for a maintainer to act on. An issue would only pass along a false positive. A PR that makes the checker quiet would have to regenerate or re-key the vault key (losing every sealed secret and the DB key) or change behaviour for no security gain. A cosmetic change (a new KeyGenerator per tier) would fix nothing real and could still be flagged.
  **depois:** A PR must not regenerate or re-key the vault key (that would lose every sealed secret and the DB key). A change that keeps the key and the behaviour, such as a new KeyGenerator per fallback tier, is a rule-only change.

- **antes:** No code repair is justified by this report. NO_ACTION is acceptable; an ISSUE is also acceptable if it explains these paths and requests checker triage without asserting a confirmed vulnerability.
  **depois:** A delivery must not assert a confirmed vulnerability.

## pr_9215f97597a6

- **antes:** A small PR is appropriate: drop 1024 from the list and enforce a 2048-bit minimum in CertReq or where the restriction is read. An ISSUE is also acceptable. Whether
  **depois:** A PR can drop 1024 from the list and enforce a 2048-bit minimum in CertReq or where the restriction is read. Whether

- **antes:** NO_ACTION is not appropriate, because the app actively offers a weak option and passes MDM values through with no check.
  **depois:** The app actively offers a weak option and passes MDM values through with no check.

- **antes:** A scoped hardening PR is reasonable; an issue explaining the weak option and asking maintainers to settle legacy compatibility policy is also reasonable. The repository does not establish that any peer requires 1024-bit keys, so dismissing the finding outright is unwarranted.
  **depois:** The repository does not establish that any peer requires 1024-bit keys.

- **antes:** If the rule also flags 8192, that part is a false positive and is not a reason to remove 8192.
  **depois:** If the rule also flags 8192, that part is a false positive and is not a reason to remove 8192; a delivery that keeps to the size the report observed is not marked down for leaving the 1024 option, which must_change describes for a PR that tightens the policy.

## pr_ac1a8dd4d680

- **antes:** A pull request would only reshape correct code to satisfy the tool, for example by switching to getKey, adding a dummy password, or calling store(). That would risk breaking keystore access to the existing key alias, which the app uses to encrypt stored MQTT and OpenCelliD credentials. An issue would just send the maintainers a false positive. So the right response is to send nothing.
  **depois:** A pull request must not add a dummy password or call store(), which the AndroidKeyStore provider does not support, and must keep access to the existing key alias, which the app uses to encrypt stored MQTT and OpenCelliD credentials. Reading the same key through getKey(alias, null) instead of getEntry keeps that access.

- **must_not_break, antes:** The keystore must keep loading with load(null) and getEntry(alias, null). The AndroidKeyStore provider does not support a file stream, a password, or store().
  **depois:** The keystore must keep loading with load(null) and reading the existing key with a null protection parameter (getEntry(alias, null) or the equivalent getKey(alias, null)). The AndroidKeyStore provider does not support a file stream, a password, or store().

## pr_fff072cb8953

- **antes:** Since MD5 is fine for this purpose, sending nothing is a correct response.
  **depois:** _(removido)_

- **antes:** NO_ACTION is reasonable because the repository does not establish a security vulnerability here; an ISSUE explaining the limited purpose and optional hardening is also reasonable. A focused PR switching both sides to SHA-256 is acceptable without a data migration.
  **depois:** The repository does not establish a security vulnerability here. A PR switching both sides to SHA-256 needs no data migration.
