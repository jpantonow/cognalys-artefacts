<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm external digest protocol before replacing SHA-1 in HashUtils

**Repository:** `StellarSand/Password-Monitor`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `invokeSuspend`
- **Class:** `com.password.monitor.utils.HashUtils$Companion$getHashPrefixAndSuffix$2`
- **File:** `app/src/main/java/com/password/monitor/utils/HashUtils.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`HashUtils.kt` reaches a governed `java.security.MessageDigest` computation using SHA-1, which is outside the configured MessageDigestSpec allow-list. The confirmed result is an algorithm-policy constraint violation; this status does not establish any additional runtime security impact.

## Why I have not prepared a pull request

A client-only SHA-2 substitution cannot be safely prepared because the digest-derived prefix is sent to an external range endpoint and the retained suffix is compared with endpoint response data. The available evidence does not show that a replacement digest representation would be accepted by the service or remain interoperable with its response format.

## Question for the maintainers

Does the external range API currently support a SHA-2 replacement for this flow, including the request-prefix encoding and partitioning, response suffix format, comparison semantics, and any migration or version-negotiation requirements?

## Possible next step

If a migration is desirable, obtain the backend/API contract or perform integration validation for the replacement digest protocol, then implement and validate a coordinated client/service migration if supported.
