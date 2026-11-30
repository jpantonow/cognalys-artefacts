<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm a compatible SHA-256 migration path for sound-classifier model digest checks

**Repository:** `woheller69/whoBIRD`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `checkModels`
- **Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`
- **File:** `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`Downloader.checkModels` invokes `MessageDigest.getInstance("MD5")` twice. This does not meet the `MessageDigestSpec` constraint, which permits SHA-256, SHA-384, or SHA-512.

## Why I have not prepared a pull request

A client-only algorithm substitution is not ready: the four fixed expected values are MD5 values, so changing only the computed digest would make comparisons fail and alter file-deletion/navigation behavior. The authoritative producer and compatibility contract for replacement values are not established. In addition, SHA-256 provider availability across all supported deployed Android runtimes has not been confirmed.

## Question for the maintainers

Which authoritative producer/update process defines `model16MD5`, `model32MD5`, `metaModelMD5`, and `metaModelV1MD5`, and can it distribute corresponding SHA-256 values atomically with a client update?

## Possible next step

If a migration is desirable, identify the expected-digest producer and all consumers, establish an atomic distribution plan for SHA-256 expected values, and confirm SHA-256 `MessageDigest` availability on every supported Android runtime/provider before preparing a coordinated migration.
