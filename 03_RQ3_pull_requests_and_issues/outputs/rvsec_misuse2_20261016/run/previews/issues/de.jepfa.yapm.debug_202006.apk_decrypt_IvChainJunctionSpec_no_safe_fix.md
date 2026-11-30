<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify ownership and upstream remediation for the reported Tink decrypt junction

**Repository:** `tink-crypto/tink-java`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `decrypt`
- **Class:** `com.google.crypto.tink.aead.internal.InsecureNonceAesGcmJce`
- **File:** `com.google.crypto.tink.aead.internal.InsecureNonceAesGcmJce`
- **Specification:** `IvChainJunctionSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The detector confirmed that a value returned by `getParams(byte[])` flows to `Cipher.init(int, Key, AlgorithmParameterSpec)` in `DECRYPT_MODE` and was previously reported at its origin. This confirms a diagnostic predicate junction only; it does not establish concrete IV/counter behavior, encryption-side nonce reuse, or a demonstrated library security defect.

## Why I have not prepared a pull request

No safe dependency change can be selected because the class-to-artifact ownership is inferred rather than established from resolved artifact contents, and no authoritative upstream source identifies an affected dependency version, fixed version, or replacement. A dependency update would also require APK inspection and analyzer reconfirmation that the reported bytecode/junction is no longer present.

## Question for the maintainers

Can you confirm which resolved artifact supplies `com.google.crypto.tink.aead.internal.InsecureNonceAesGcmJce` in the shipped APK, and whether an authoritative upstream advisory, release note, or fix identifies an affected version and compatible remediation for this reported junction?

## Possible next step

If a migration is desirable, obtain authoritative artifact ownership and upstream remediation information before selecting any dependency change. If a change is identified, verify the rebuilt APK’s resolved contents and rerun the analyzer against the shipped artifact.
