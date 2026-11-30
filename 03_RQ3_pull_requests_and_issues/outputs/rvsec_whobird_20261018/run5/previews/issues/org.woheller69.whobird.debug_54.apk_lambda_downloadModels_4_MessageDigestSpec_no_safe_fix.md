<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in lambda$downloadModels$4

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

The reported constraint is violated: the complete reviewed Downloader.java source has four governed java.security.MessageDigest.getInstance calls with literal "MD5", while the MessageDigest rule permits only SHA-256, SHA-384, or SHA-512. Those digests are used to accept or reject downloaded model artifacts.

## Why I have not prepared a pull request

I have not opened a pull request yet because The exact target is not a complete method and is insufficient in scope to apply the required all-artifact SHA-256 migration and removal of the legacy MD5 acceptance path, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
