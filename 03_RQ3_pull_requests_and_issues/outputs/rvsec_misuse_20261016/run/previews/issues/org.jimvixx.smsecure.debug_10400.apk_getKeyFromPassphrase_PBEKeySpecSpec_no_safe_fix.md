<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for PBEKeySpecSpec finding in getKeyFromPassphrase

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getKeyFromPassphrase`
- **Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`
- **File:** `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java`
- **Specification:** `PBEKeySpecSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The reported getKeyFromPassphrase method invokes javax.crypto.spec.PBEKeySpec(char[], byte[], int), an overload explicitly forbidden by the governing CrySL rule (C1, C2, C3). The same source also contains another forbidden three-argument construction and no clearPassword() lifecycle cleanup (C1, C5).

## Why I have not prepared a pull request

I have not opened a pull request yet because CONSTANT_KEY_MATERIAL_KEPT, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
