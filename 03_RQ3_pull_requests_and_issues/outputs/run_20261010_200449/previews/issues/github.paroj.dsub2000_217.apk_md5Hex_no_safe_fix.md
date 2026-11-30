<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm compatibility requirements before replacing MD5 in Util.md5Hex

**Repository:** `paroj/DSub2000`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `md5Hex`
- **Class:** `github.paroj.dsub2000.util.Util`
- **File:** `app/src/main/java/github/paroj/dsub2000/util/Util.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

`Util.md5Hex` calls `MessageDigest.getInstance("MD5")`, which does not meet the configured MessageDigestSpec constraint permitting SHA-256, SHA-384, or SHA-512. The method's output is also used for persisted JPEG names and as the REST query parameter `t`.

## Why I have not prepared a pull request

No client-only change is ready because replacing the digest would change persisted JPEG names and an out-of-process REST token representation without an established compatibility decision. The selected replacement algorithm must also be confirmed as available on supported Android runtimes and configured providers.

## Question for the maintainers

Should `Util.md5Hex` remain unchanged pending a coordinated compatibility plan, or is there an approved migration that preserves discovery of existing MD5-named JPEG files and confirms the REST `t` parameter's accepted replacement digest representation?

## Possible next step

If a migration is desirable, confirm the compatibility and migration decision for persisted names and the REST token; if a replacement is approved, validate the selected governed algorithm on supported Android/provider configurations before implementing it.
