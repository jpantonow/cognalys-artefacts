<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for PBEKeySpecSpec finding in <init>

**Repository:** `mtotschnig/MyExpenses`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `<init>`
- **Class:** `com.google.android.vending.licensing.AESObfuscator`
- **File:** `PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java`
- **Specification:** `PBEKeySpecSpec`
- **Analysis tool:** `ape`

## What the analysis found

The reported constraint is violated: AESObfuscator constructs the governed four-argument javax.crypto.spec.PBEKeySpec with literal iterationCount 1024, while the verified PBEKeySpec rule requires iterationCount >= 10000 (CLM-001, CLM-002). Independently, the resolved caller supplies a static salt and the constructor omits the required clearPassword() lifecycle step (CLM-003, CLM-005).

## Why I have not prepared a pull request

No pull request was generated because deterministic post-adjudication validation blocked generation: SYMBOL_NOT_DECLARED_IN_REPOSITORY; CHECKED_EXCEPTION_NOT_PROPAGATED.

## Question for the maintainers

Could the maintainers clarify or validate the unresolved scope and compatibility assumptions before a patch is prepared?

## Possible next step

If a migration is desirable, resolve the recorded blockers, rerun the same finding, and retain human review and validation before publication.
