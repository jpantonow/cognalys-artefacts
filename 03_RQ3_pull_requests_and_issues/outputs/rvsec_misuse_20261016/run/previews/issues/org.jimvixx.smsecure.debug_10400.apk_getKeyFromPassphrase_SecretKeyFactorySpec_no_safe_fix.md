<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for SecretKeyFactorySpec finding in getKeyFromPassphrase

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getKeyFromPassphrase`
- **Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`
- **File:** `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java`
- **Specification:** `SecretKeyFactorySpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The governed SecretKeyFactory.getInstance(String) call supplies the literal "PBEWITHSHA1AND128BITAES-CBC-BC", which is not a member of SecretKeyFactorySpec's explicit permitted-algorithm set.

## Why I have not prepared a pull request

I have not opened a pull request yet because EXISTING_TEST_EXPECTATIONS_REWRITTEN; CONSTANT_KEY_MATERIAL_KEPT, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
