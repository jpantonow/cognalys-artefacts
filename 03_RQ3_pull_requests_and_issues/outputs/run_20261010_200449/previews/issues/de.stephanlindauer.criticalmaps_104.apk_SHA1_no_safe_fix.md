<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm migration plan for SHA-1-derived transmitted identifiers

**Repository:** `CriticalMaps/criticalmaps-android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `SHA1`
- **Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`
- **File:** `app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

AeSimpleSHA1.SHA1 obtains a java.security.MessageDigest using the literal "SHA-1", which does not meet the configured MessageDigestSpec constraint permitting SHA-256, SHA-384, or SHA-512. The resulting values are transmitted identifiers, so replacing the digest algorithm would change externally observable values.

## Why I have not prepared a pull request

No client-only PR is ready because changing SHA-1 to SHA-256 would change every transmitted digest value. The available evidence does not establish whether backend services, other programs, retained values, or earlier releases accept or remain interoperable with those changed values; the supplied policy excludes externally transmitted digest values from client-only authorization.

## Question for the maintainers

Do the systems that receive, retain, validate, or compare the SHA-1-derived chat identifier and changing device token support a coordinated migration to new digest values, including compatibility with values produced by earlier releases?

## Possible next step

If a migration is desirable, confirm the external compatibility contract and, if migration is supported, define and authorize the coordinated client/backend or protocol migration before preparing an implementation.
