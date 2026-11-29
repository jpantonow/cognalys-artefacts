<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in sha1

**Repository:** `QuantumBadger/RedReader`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `sha1`
- **Class:** `org.quantumbadger.redreader.common.General`
- **File:** `src/main/java/org/quantumbadger/redreader/common/General.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`General.sha1` passes the literal `"SHA-1"` to `java.security.MessageDigest.getInstance`; SHA-1 is outside the MessageDigestSpec allow-list for the reported algorithm constraint. [C-001, C-002]

## Why I have not prepared a pull request

I have not opened a pull request yet because RENAME_TARGET_ALREADY_DECLARED; STORED_DERIVED_VALUE_CHANGED; UNNECESSARY_PUBLIC_API_EXPANSION, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
