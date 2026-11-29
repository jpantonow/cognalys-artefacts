<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MacSpec finding in hmac_sha

**Repository:** `chrismiceli/motp`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `hmac_sha`
- **Class:** `org.cry.otp.TOTP`
- **File:** `app/src/main/java/org/cry/otp/TOTP.java`
- **Specification:** `MacSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

TOTP.gen has a reachable shaType == 0 branch that selects the literal HmacSHA1 and supplies it through hmac_sha's crypto parameter to the resolved one-argument javax.crypto.Mac.getInstance call. HmacSHA1 is outside MacSpec's declared allow-list.

## Why I have not prepared a pull request

I have not opened a pull request yet because PROTOCOL_MANDATED_ALGORITHM, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
