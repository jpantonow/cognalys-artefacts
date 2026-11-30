<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible KeyStore issue in CryptoManager.getOrCreateKey

**Repository:** `christianrowlands/android-network-survey`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `getOrCreateKey`
- **Class:** `com.craxiom.networksurvey.util.CryptoManager`
- **File:** `networksurvey/src/main/java/com/craxiom/networksurvey/util/CryptoManager.kt`
- **Specification:** `KeyStoreSpec`
- **Analysis tool:** `ape`

## What the analysis found

While reviewing a reported KeyStore finding in CryptoManager.getOrCreateKey, the analysis did not confirm the reported condition, but the source does appear to break another requirement the same specification states: The type argument passed to a modeled KeyStore.getInstance call must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12. ANDROID_KEYSTORE is declared in CryptoManager as the literal "AndroidKeyStore" and is passed to the resolved java.security.KeyStore.getInstance call. That literal is not one of the five values required by the specification.

## Why I have not prepared a pull request

No pull request was prepared: the originally reported condition was not confirmed, and this separate observation has not been reviewed by a maintainer.

## Question for the maintainers

Is this the intended behaviour, or would a patch be welcome?

## Possible next step

If a migration is desirable, confirm whether a change is wanted, then a validated patch can be prepared for review.
