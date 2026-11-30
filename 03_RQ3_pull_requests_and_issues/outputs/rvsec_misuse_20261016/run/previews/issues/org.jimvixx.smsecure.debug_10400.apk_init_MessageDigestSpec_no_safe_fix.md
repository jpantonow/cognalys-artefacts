<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in <init>

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `<init>`
- **Class:** `org.jimvixx.smsecure.ConversationListAdapter`
- **File:** `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

ConversationListAdapter constructs a governed java.security.MessageDigest with the literal "SHA1", which violates the MessageDigestSpec factory-algorithm allow-list requiring SHA-256, SHA-384, or SHA-512.

## Why I have not prepared a pull request

I have not opened a pull request yet because case policy requires at least one concrete test-file edit, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
