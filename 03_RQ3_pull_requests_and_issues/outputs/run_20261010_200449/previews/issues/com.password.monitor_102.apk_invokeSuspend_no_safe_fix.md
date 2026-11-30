<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm digest contract and SHA-1 injection binding for HashUtils lookup

**Repository:** `StellarSand/Password-Monitor`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `invokeSuspend`
- **Class:** `com.password.monitor.utils.HashUtils$Companion$getHashPrefixAndSuffix$2`
- **File:** `app/src/main/java/com/password/monitor/utils/HashUtils.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

The reported MessageDigest constraint is confirmed: HashUtils consumes a digest rendered as SHA-1, which is outside the verified allow-list of SHA-256, SHA-384, and SHA-512. The supplied source does not include the dependency-injection binding or MessageDigest construction site that selects SHA-1.

## Why I have not prepared a pull request

No PR is ready because there is no resolved repository edit target for the injected digest. In addition, changing the digest would change both the prefix sent to ApiService and the suffix used for response matching; the endpoint's required algorithm, length, and representation are unknown, so a client-only change could break the lookup protocol.

## Question for the maintainers

What digest algorithm, length, and representation does the ApiService prefix/suffix lookup contract require, and does it support a coordinated migration from SHA-1?

## Possible next step

If a migration is desirable, confirm the external digest contract and identify the dependency-injection binding or factory that creates the SHA-1 MessageDigest. If the backend contract supports a coordinated migration, update the producer and validate the end-to-end request/response lookup semantics.
