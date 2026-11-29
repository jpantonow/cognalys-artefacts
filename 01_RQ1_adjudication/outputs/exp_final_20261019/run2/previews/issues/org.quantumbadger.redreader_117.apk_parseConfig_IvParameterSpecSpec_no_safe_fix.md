<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the configuration ciphertext IV contract used by General.parseConfig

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

`General.parseConfig` passes a newly allocated 16-byte zero-filled array to `IvParameterSpec(byte[])`. No write or randomized source reaches that array before the call, so the required randomized-IV predicate is not satisfied. The available material does not establish the encryption producer or the `b2` record format.

## Why I have not prepared a pull request

A local replacement of the fixed IV with random bytes would not be safe: decryption must use the IV/parameters corresponding to the ciphertext. The packet does not include the ciphertext producer or format definition needed to determine where an IV is stored, derived, or associated, and the compatibility contract for existing records is unresolved.

## Question for the maintainers

For the `b2` configuration ciphertext consumed by `General.parseConfig`, does its producer embed or otherwise associate a per-record IV, or is it intentionally encrypted with the fixed all-zero 16-byte IV used by the current decryption code?

## Possible next step

If a migration is desirable, review the `b2` encryption producer and persisted-record contract, then decide whether existing records use a legacy fixed IV, carry an IV, derive one by convention, or require a migration path. A change should be prepared only after that contract is confirmed.
