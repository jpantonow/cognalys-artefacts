<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm compatibility contract before replacing SHA-1 digest generation

**Repository:** `CriticalMaps/criticalmaps-android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `SHA1`
- **Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`
- **File:** `app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`AeSimpleSHA1.SHA1` supplies the literal `SHA-1` to `java.security.MessageDigest.getInstance(String)`, which is outside the configured permitted SHA-256/SHA-384/SHA-512 set. The digest values are transmitted out of process, and their external acceptance or comparison contract has not been established.

## Why I have not prepared a pull request

No PR is ready because replacing SHA-1 with SHA-256 would change the transmitted digest representation. Compilation, unit tests, and source rechecking cannot verify compatibility with the receiving service or with earlier-release and persisted consumers.

## Question for the maintainers

Do the receiving service and any earlier-release or persisted consumers of the transmitted `identifier` and `device` digest values accept a SHA-256 output-length and representation change, or should this be handled as a coordinated compatibility migration?

## Possible next step

If a migration is desirable, verify the external and cross-release contract for `identifier` and `device`; if the new representation is not universally accepted, define and approve a coordinated compatibility migration before changing the algorithm.
