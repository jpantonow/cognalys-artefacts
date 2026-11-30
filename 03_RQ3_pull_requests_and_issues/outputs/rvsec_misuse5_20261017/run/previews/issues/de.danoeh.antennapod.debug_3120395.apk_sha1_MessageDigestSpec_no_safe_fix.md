<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm Authorization digest contract before addressing SHA-1 MessageDigest rule finding

**Repository:** `AntennaPod/AntennaPod`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `sha1`
- **Class:** `de.danoeh.antennapod.net.discovery.PodcastIndexPodcastSearcher`
- **File:** `net/discovery/src/main/java/de/danoeh/antennapod/net/discovery/PodcastIndexPodcastSearcher.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

Static analysis reports an invalid MessageDigest call sequence in PodcastIndexPodcastSearcher.sha1 because the SHA-1 factory invocation does not satisfy the rule's required factory-algorithm predicate; the subsequent update(byte[]) and digest() calls are otherwise structurally ordered. The report does not confirm a runtime failure or security impact.

## Why I have not prepared a pull request

The digest contributes to an Authorization value governed by an external service contract. Changing the algorithm or encoding without confirmation of service acceptance and rollout requirements could break authorization compatibility; local build and test validation cannot establish that contract.

## Question for the maintainers

Does the receiving service accept a non-SHA-1 Authorization digest algorithm and corresponding encoding, and if so, is there an approved coordinated rollout/versioning path for changing this client value?

## Possible next step

If a migration is desirable, obtain the service contract decision, including accepted algorithm, encoding, and any migration/versioning requirements. If a compatible migration is approved, prepare a coordinated client and service/protocol change; otherwise, document the intentional SHA-1 compatibility requirement for review of the static-analysis finding.
