<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the configuration-ciphertext producer before changing parseConfig IV handling

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `parseConfig`
- **Class:** `org.quantumbadger.redreader.common.General`
- **File:** `src/main/java/org/quantumbadger/redreader/common/General.kt`
- **Specification:** `IvParameterSpecSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`General.parseConfig` passes a newly allocated, unwritten zero-filled `ByteArray(16)` to `IvParameterSpec(byte[])`; no randomized provenance was observed for that IV material. The corresponding encryption-side IV handling and ciphertext/configuration representation have not been identified.

## Why I have not prepared a pull request

No behavior-preserving patch is ready because changing the decrypt-side IV alone would not establish a matching encryption-side change. It could also break decryption of existing or externally produced configuration ciphertext if the fixed IV is part of the established format.

## Question for the maintainers

Which component or format boundary produces the configuration ciphertext consumed by `General.parseConfig`?

## Possible next step

If a migration is desirable, identify the ciphertext producer or documented record-format owner, then determine whether existing configuration ciphertext uses the fixed IV and what backward-reading or migration behavior is required before designing a compatible change.
