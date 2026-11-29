<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for KeyPairGeneratorSpec finding in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `CertReq`
- **Class:** `systems.sieber.droid_scep.ScepClient`
- **File:** `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`
- **Specification:** `KeyPairGeneratorSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The tracked java.security.KeyPairGenerator is created for RSA, initialized through CertReq's integer isKeyLen parameter, and used to generate a key pair; a runtime observation established that isKeyLen was 8192 at initialize. This violates the reported RSA integer-key-size constraint requiring 3072 or 4096 bits.

## Why I have not prepared a pull request

I have not opened a pull request yet because CALLER_SUPPLIED_VALUE_OVERRIDDEN, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
