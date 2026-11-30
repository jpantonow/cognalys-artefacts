<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `mtotschnig/MyExpenses`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `<init>`
- **Class:** `com.google.android.vending.licensing.AESObfuscator`
- **File:** `PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java`
- **Specification:** `IvParameterSpecSpec`
- **Analysis tool:** `ape`

## Observed behavior

The dynamic analysis reported:

> no randomized source of the iv given to IvParameterSpec(byte[]) was observed

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
