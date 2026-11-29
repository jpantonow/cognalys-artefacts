# ANALYSIS

## 1. Evidence
- Reported class: `commons/src/androidMain/.../model/preferences/SecretEncryption.android.kt` (the Android actual; the desktop actual in `jvmMain` and the `expect` in `jvmAndroid` are not the reported build). Read in full. [confirmed]
- Rule part concerned: argument value (`randomized[src]` for the IV passed to `GCMParameterSpec(tagLen, src)`). tagLen is `GCM_TAG_LENGTH_BITS = 128` (line ~48), within the accepted set. Only the two-argument constructor is used (line 177). [confirmed]
- The call is `javax.crypto.spec.GCMParameterSpec` (import line 34), the real platform class. [confirmed]
- IV origin: `encrypt` calls `cipher.init(Cipher.ENCRYPT_MODE, getKey())` with no IV (line 156), then stores `cipher.iv` as a prefix of the output (lines 157-159). `decrypt` takes the first 12 bytes of its input (line 174) and passes them to `GCMParameterSpec` (line 177). So the decrypt IV is whatever the keystore generated at encryption time. [confirmed]
- Key: `KeyGenParameterSpec.Builder` at lines 117 and 136, with no `setRandomizedEncryptionRequired(false)` anywhere in the file, so the platform default (randomized encryption required) applies. [confirmed absent in this file; platform default from documented Android behaviour, not re-fetched this session]
- Library or copied code: file is the project's own `commons` module, with the project's licence header. [confirmed]
- Callers of `decrypt`: EncryptedDataStore, EncryptedMlsGroupStateStore, EncryptedMarmotMessageStore, EncryptedPublishObligationStore, EncryptedKeyPackageBundleStore, KeyStoreCordnBlobCipher (all certain, by grep of `encryption.decrypt(` on a `SecretEncryption`). They all pass bytes previously produced by `encrypt` and read back from file or preferences. Search of commons jvmAndroid, androidMain, jvmMain/cordn: partial for the rest of the repo (amethyst/AccountRoster.kt mentions the class, not examined further).
- Suppressions: only `@Suppress("DEPRECATION")` for `isInsideSecureHardware` (line 103), unrelated.
- minSdk 26 (`gradle/libs.versions.toml:20`).
- Tests: `commons/src/jvmTest/.../SecretEncryptionTest.kt` exercises the desktop actual (round trip, different ciphertext per call). No test for the Android actual in the unit-test source set.
- Completeness: target source complete; callers partial; tests partial; stored data: single writer (`encrypt`) and reader (`decrypt`) pair in the class, format `IV(12) || ciphertext+tag`.

## 2. Research
Web research was not done in this session; I worked from the rule text given in the task and from the repository. General facts relied on, from the Android and JCA documentation as I know it and not re-verified here: an AndroidKeyStore AES/GCM key generated with the default (randomized encryption required) refuses a caller-supplied IV on encryption; the provider generates the IV and `Cipher.getIV()` returns it; decryption must be given that IV through `GCMParameterSpec`. No external standard fixes this value. Unknown / open: how RVSec traces `randomized[src]` through `copyOfRange` of stored bytes (the rule leaves that undefined).

## 3. Facts and decision
Facts:
1. Encrypt does not supply an IV; the provider generates it and the code stores `cipher.iv` (SecretEncryption.android.kt:156-159). confirmed
2. Decrypt reads the IV back from the stored ciphertext prefix (lines 174-177). confirmed
3. The key is an AndroidKeyStore AES key with default randomized-encryption setting (lines 117-141). confirmed
4. Tag length 128 bits is in the accepted set. confirmed
5. No constant, Random, or time-derived IV exists in the class. confirmed absent (searched the file).

Requirements:
- tagLen in the accepted set: holds (4).
- randomized[src]: holds at origin (1, 2, 3); RVSec cannot trace it across storage. Not a code defect.
- offset/len/length constraints: not applicable to the two-argument constructor; undecided in the rule itself.

Judgements: (a) cause in code: not a defect; the value is provider-generated and read back. (b) rule broken: not confirmed as a real defect; the reporting gap is that the IV passes through stored bytes. (c) security impact: no security impact. (d) compatibility of any change: regression risk (stored data would break, and a caller IV would be refused by the key). (e) scope: not applicable.

Who it serves: it encrypts app data at rest (account secrets, Marmot state, messages) for the same app and device; runs always on Android.

Decision: provider-generated IV (3.14). Any draft that satisfies the checker would replace the provider's IV with one the code chooses, which the key refuses (7.9) and which would break existing stored data. Outcome: NO_ACTION.md, "violation without security impact".

## 4. Plan
None: no PR chosen. Edits considered: (1) generate our own IV with SecureRandom and pass it to `init` on encrypt: ruled out, the AndroidKeyStore key refuses caller IVs; (2) `setRandomizedEncryptionRequired(false)`: ruled out, does not change existing keys and weakens the guarantee; (3) wrap or move the IV copy: changes nothing the checker sees (4.6).

## 5. Drafts
No draft made (8.6 applies before any draft).

## 6. Checks
Not run; no diff.

## 7. Review
Not run; no diff.

## 8. Redrafts
None.

## 9. Build
Not run; no source change. Working tree is clean (`git status --short` empty).

## 10. Text
Wrote NO_ACTION.md.
