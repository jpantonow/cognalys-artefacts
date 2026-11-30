<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify whether the reported AndroidKeystoreAesGcm junction requires dependency action

**Repository:** `tink-crypto/tink-java`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `decryptInternal`
- **Class:** `com.google.crypto.tink.integration.android.AndroidKeystoreAesGcm`
- **File:** `com.google.crypto.tink.integration.android.AndroidKeystoreAesGcm`
- **Specification:** `IvChainJunctionSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The analysis confirms only that the GCMParameterSpec created in AndroidKeystoreAesGcm.decryptInternal flows to Cipher.init as the AlgorithmParameterSpec argument. This matches the detector's origin-to-sink association, but does not establish IV or counter reuse, an encryption-side defect, or an affected Tink version.

## Why I have not prepared a pull request

No safe dependency change is available. There is no authoritative evidence that Tink Android 1.8.0 has the alleged defect or that a later version fixes it, and no supported fixed Tink release or compatible androidx.security:security-crypto parent release has been identified. The examined build configuration also does not provide an editable declared version target for Tink.

## Question for the maintainers

Is there authoritative upstream guidance identifying a supported androidx.security:security-crypto upgrade path that resolves a confirmed issue in its transitive com.google.crypto.tink:tink-android 1.8.0 dependency?

## Possible next step

If a migration is desirable, obtain authoritative upstream remediation guidance before considering a dependency update or publishing this as a dependency remediation.
