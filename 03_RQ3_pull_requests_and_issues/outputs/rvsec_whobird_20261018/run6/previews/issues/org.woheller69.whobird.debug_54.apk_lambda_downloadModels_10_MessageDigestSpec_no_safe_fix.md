<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in lambda$downloadModels$10

**Repository:** `woheller69/whoBIRD`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `lambda$downloadModels$10`
- **Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`
- **File:** `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

Four resolved java.security.MessageDigest.getInstance calls use the literal MD5, which violates the reported MessageDigest rule constraint requiring SHA-256, SHA-384, or SHA-512. These digests gate acceptance of downloaded model and meta-model artifacts before completion state is set.

## Why I have not prepared a pull request

I have not opened a pull request yet because STORED_DERIVED_VALUE_CHANGED; STORED_DERIVED_VALUE_CHANGED; STORED_DERIVED_VALUE_CHANGED, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
