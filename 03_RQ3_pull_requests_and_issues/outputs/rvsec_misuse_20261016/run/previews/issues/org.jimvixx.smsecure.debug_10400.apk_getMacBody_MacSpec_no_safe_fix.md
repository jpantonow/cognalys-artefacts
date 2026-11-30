<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible Mac issue in MasterCipher.getMacBody

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getMacBody`
- **Class:** `org.jimvixx.smsecure.crypto.MasterCipher`
- **File:** `app/src/main/java/org/jimvixx/smsecure/crypto/MasterCipher.java`
- **Specification:** `MacSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

While reviewing a reported Mac finding in MasterCipher.getMacBody, the analysis did not confirm the reported condition, but the source does appear to break another requirement the same specification states: The algorithm supplied to the `javax.crypto.Mac.getInstance(String)` call that creates the shared `hmac` field belongs to the MacSpec algorithm allowlist. The constructor calls `Mac.getInstance("HmacSHA1")`. The verified rule allowlist contains nine explicit values and does not include `HmacSHA1`.

## Why I have not prepared a pull request

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything.

## Question for the maintainers

Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

## Possible next step

If a migration is desirable, if you would like a change here, I can prepare one and validate that the project still builds.
