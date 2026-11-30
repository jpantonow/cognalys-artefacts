<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the artifact that supplies the packaged Conscrypt certificate verifier

**Repository:** `google/conscrypt`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `verifyInternal`
- **Class:** `org.conscrypt.OpenSSLX509Certificate`
- **File:** `org.conscrypt.OpenSSLX509Certificate`
- **Specification:** `SignatureSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The detector matched a call to `java.security.Signature.initVerify(PublicKey)` and reported that its `generatedPubkey[publicKey]` provenance predicate was not established. The available rule does not define that predicate as a runtime public-key-validity requirement, so the evidence does not establish a runtime security impact or an upstream Conscrypt defect.

## Why I have not prepared a pull request

No repository source is available for the reported third-party class, and the shipped binary has not been conclusively attributed to a declared artifact or upgrade target. There is also no authoritative advisory, changelog, or upstream fix showing that a candidate Conscrypt version is defective or that a later version resolves this detector condition.

## Question for the maintainers

Which resolved artifact and dependency path supplies the packaged `org.conscrypt.OpenSSLX509Certificate` class containing `verifyInternal`?

## Possible next step

If a migration is desirable, resolve the owning artifact and parent dependency path for the packaged class. If an owner is confirmed, check authoritative upstream release or advisory material for a documented defect and fixed version before considering a dependency change.
