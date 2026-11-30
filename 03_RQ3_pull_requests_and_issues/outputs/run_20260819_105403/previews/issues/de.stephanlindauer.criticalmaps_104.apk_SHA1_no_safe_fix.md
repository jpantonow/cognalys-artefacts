<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify migration policy for SHA-1-derived outbound identifier and device fields

**Repository:** `CriticalMaps/criticalmaps-android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software security analysis.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `SHA1`
- **Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`
- **File:** `app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `ape`

## What the analysis found

AeSimpleSHA1.SHA1(String) explicitly requests `MessageDigest.getInstance("SHA-1")`, outside the configured MessageDigest rule's SHA-256/SHA-384/SHA-512 allowlist. Its output is used as ChatModel's `identifier` and as UserModel's changing device token, which PutLocationHandler sends as JSON field `device`. The supplied evidence does not establish an authentication, integrity, or other concrete security property.

## Why I have not prepared a pull request

No PR was prepared because a digest substitution changes a tested legacy output and values placed in externally exchanged JSON fields. The supplied corpus lacks PostChatmessagesHandler and backend/deployed-client compatibility evidence, so an unversioned client-only change could alter identifier or device behavior without a verified rollout path.

## Question for the maintainers

Does the deployed service treat `identifier` and `device` as opaque client-generated strings, or does it require legacy SHA-1 or 40-character values, compare them with stored values, validate their format, or need a versioned rollout?

## Possible next step

If a migration is desirable, after the protocol owner supplies the missing chat transport and backend contract and authorizes compatibility behavior, conditionally prepare a coordinated migration for AeSimpleSHA1, ChatModel, UserModel, any affected transport or response consumers, and exact regression and integration tests.
