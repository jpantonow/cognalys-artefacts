<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the SHA-1 fingerprint call path and compatibility contract

**Repository:** `M66B/FairEmail`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getFingerprint`
- **Class:** `eu.faircode.email.Helper`
- **File:** `app/src/main/java/eu/faircode/email/Helper.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

Across 44 measured runs, `SHA1` reached `java.security.MessageDigest.getInstance(hash)` in `Helper.getFingerprint`. SHA-1 is outside the verified `MessageDigestSpec` allow-list. The available evidence does not establish the SHA-1-producing source expression or the complete resolved caller/overload set, and it does not establish the fingerprint value’s compatibility contract.

## Why I have not prepared a pull request

No safe edit can be prepared because the method receives the algorithm dynamically and the available caller snippet has incompatible arity. Replacing the observed SHA-1 value without locating the supplying caller could alter unrelated algorithm behavior. Additionally, changing the digest could change fingerprint bytes and text in ways that affect unresolved persisted or external comparison contracts.

## Question for the maintainers

Can you identify the resolved caller/overload that supplies `SHA1` to the reviewed two-argument `Helper.getFingerprint` path and confirm whether that path’s fingerprint representation must remain compatible with any stored, transmitted, cross-release, protocol, identity, or external comparison value?

## Possible next step

If a migration is desirable, use the identified caller/overload and its compatibility requirements to decide whether a scoped migration is intended, then validate that all intended SHA-1 paths are covered while unrelated algorithm selections and required fingerprint representations remain valid.
