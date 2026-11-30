<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm packaged Firebase Crashlytics version for SHA-1 constraint finding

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

The detector associates a `java.security.MessageDigest.getInstance` invocation in third-party Firebase Crashlytics `CommonUtils.hash` code with SHA-1. SHA-1 is outside the verified `MessageDigestSpec` allow-list, so the reported algorithm-constraint predicate is violated. The exact packaged Firebase Crashlytics artifact and version are not established, and runtime security impact has not been confirmed.

## Why I have not prepared a pull request

No safe dependency change can be prepared because the affected packaged artifact/version is unresolved and no authoritative upstream advisory, release note, or fix commit identifies a corrected Firebase Crashlytics version. In addition, replacing SHA-1 would change digest values and lengths, while the available evidence does not establish whether those values are persisted, transmitted, exported, or compared across processes or releases.

## Question for the maintainers

Which exact resolved `com.google.firebase:firebase-crashlytics` artifact and version was packaged into the analyzed APK?

## Possible next step

If a migration is desirable, identify the resolved artifact/version in the analyzed APK. If it can be established, review authoritative upstream remediation information and verify the digest consumer and cross-release compatibility contract before considering an upgrade or other change.
