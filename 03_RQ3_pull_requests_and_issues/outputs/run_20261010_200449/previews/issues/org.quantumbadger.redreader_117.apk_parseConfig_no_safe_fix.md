<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the CBC IV contract for configuration ciphertext `b2` in `General.parseConfig`

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `parseConfig`
- **Class:** `org.quantumbadger.redreader.common.General`
- **File:** `src/main/java/org/quantumbadger/redreader/common/General.kt`
- **Specification:** `IvParameterSpecSpec`
- **Analysis tool:** `ape`

## What the analysis found

`General.parseConfig` passes `ByteArray(16)` to the one-argument `IvParameterSpec` constructor and uses it to initialize `AES/CBC/PKCS5PADDING` in `DECRYPT_MODE`. The detector reported that no randomized IV source was observed. The available source does not establish how `b2` was produced or where its corresponding CBC IV is represented.

## Why I have not prepared a pull request

No safe PR is ready because replacing the IV would require knowing the ciphertext producer and record layout. Changing the IV or configuration representation without that contract could make persisted or externally supplied configuration records unreadable, and no authorized migration or legacy-read behavior is established.

## Question for the maintainers

What is the authoritative producer/record format for configuration ciphertext `b2`, specifically how is its CBC IV associated with the ciphertext and what compatibility behavior is required for existing or externally supplied records?

## Possible next step

If a migration is desirable, confirm the `b2` producer/IV format and required compatibility policy. With that contract, implement the corresponding decrypt path and, if needed, an approved migration or legacy-read path.
