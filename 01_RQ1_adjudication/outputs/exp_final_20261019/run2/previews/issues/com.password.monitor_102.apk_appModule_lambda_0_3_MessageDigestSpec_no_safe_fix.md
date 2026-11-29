<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm remote range-endpoint digest contract before replacing SHA-1

**Repository:** `StellarSand/Password-Monitor`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `appModule$lambda$0$3`
- **Class:** `com.password.monitor.koin_di.AppModuleKt`
- **File:** `app/src/main/java/com/password/monitor/koin_di/AppModule.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The DI module calls `MessageDigest.getInstance("SHA-1")` in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt`. SHA-1 is outside the configured `MessageDigestSpec` allow-list, which permits SHA-256, SHA-384, and SHA-512.

## Why I have not prepared a pull request

A client-only algorithm replacement is not ready because changing the digest changes the hexadecimal digest and the five-character prefix sent to the remote range endpoint. Build and local test validation cannot establish whether the endpoint accepts a new algorithm, encoding, or comparison behavior.

## Question for the maintainers

Does the remote range endpoint support a SHA-256, SHA-384, or SHA-512 hexadecimal digest prefix in place of the current SHA-1-derived five-character prefix, and if so, what migration and comparison contract should the client use?

## Possible next step

If a migration is desirable, confirm the endpoint’s supported digest algorithm, prefix representation, and migration semantics; then implement and validate the corresponding coordinated client change.
