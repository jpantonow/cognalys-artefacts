<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the resolved Crashlytics artifact and supported remediation for modeled SHA-1 usage

**Repository:** `firebase/firebase-android-sdk`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `hash`
- **Class:** `com.google.firebase.crashlytics.internal.common.CommonUtils`
- **File:** `com.google.firebase.crashlytics.internal.common.CommonUtils`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

The detector associated a modeled `MessageDigest` acquisition in `com.google.firebase.crashlytics.internal.common.CommonUtils.hash` with SHA-1, which is outside the verified rule allow-list. The supplied evidence does not establish the actual resolved Firebase Crashlytics artifact/version or its implementation.

## Why I have not prepared a pull request

No safe dependency change can be prepared because the resolved artifact/version and an authoritative upstream-fixed version are unknown. A digest-algorithm change also has unresolved output-compatibility implications and unverified availability on deployed Android/JCA providers.

## Question for the maintainers

Can you provide the resolved dependency graph identifying the Firebase Crashlytics artifact/version that supplies `CommonUtils.hash`, together with authoritative upstream evidence for a supported replacement version or remediation?

## Possible next step

If a migration is desirable, review the resolved dependency graph and upstream Firebase remediation evidence. If a replacement is considered, separately assess digest-output contracts and verify the selected algorithm on the deployed provider configuration before approving a change.
