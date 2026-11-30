<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify checksum-contract migration from MD5 to SHA-256 for sound-classifier model downloads

**Repository:** `woheller69/whoBIRD`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `lambda$downloadModels$4`
- **Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`
- **File:** `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The governed `MessageDigest.getInstance` calls in `Downloader.lambda$downloadModels$4` select the literal `MD5`. This does not satisfy `MessageDigestSpec`, which permits SHA-256, SHA-384, or SHA-512 variants. The available status does not establish a runtime security impact.

## Why I have not prepared a pull request

No safe client-only patch is ready because the authoritative replacement checksum values and their artifact/distribution compatibility contract are unknown. A change must also preserve rejection of nonmatching files and be reviewed for SHA-256 behavior on the supported Android/device baseline.

## Question for the maintainers

Which authoritative model-artifact producer owns the embedded expected checksums, and can it provide the corresponding SHA-256 values while confirming whether any releases or other consumers must continue to accept MD5?

## Possible next step

If a migration is desirable, identify the checksum producer and obtain authoritative SHA-256 values and migration requirements for every affected artifact and consumer; then validate the updated download verification behavior, including supported Android/device coverage.
