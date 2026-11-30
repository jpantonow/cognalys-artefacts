<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in checkModels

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

The governed java.security.MessageDigest.getInstance calls in Downloader.java use the literal MD5, which violates the MessageDigestSpec algorithm allow-list requiring SHA-256, SHA-384, or SHA-512. The digest values gate acceptance and deletion of downloaded model artifacts, making this an internal artifact-integrity check. (CLM-001, CLM-005, CLM-008)

## Why I have not prepared a pull request

I have not opened a pull request yet because Required changes extend beyond the exact target method: expected artifact digest constants and MessageDigest calls in downloadModels are not available for modification, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
