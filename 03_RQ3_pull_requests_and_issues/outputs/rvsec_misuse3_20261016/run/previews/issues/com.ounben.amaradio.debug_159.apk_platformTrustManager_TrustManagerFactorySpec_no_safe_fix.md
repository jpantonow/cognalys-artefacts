<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify intended handling of platform default trust store initialization in `Platform.platformTrustManager`

**Repository:** `lysine-dev/okhttp`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `platformTrustManager`
- **Class:** `okhttp3.internal.platform.Platform`
- **File:** `okhttp3.internal.platform.Platform`
- **Specification:** `TrustManagerFactorySpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The reviewed `Platform.platformTrustManager` flow obtains a `TrustManagerFactory`, initializes it with a null `KeyStore`, and then calls `getTrustManagers` on that same factory. The verified CrySL initialization rule requires generated-key-store provenance for the initialization argument, which the reviewed null reference cannot provide. This is a dependency-rule constraint finding; no runtime security impact has been confirmed.

## Why I have not prepared a pull request

No safe dependency update can be proposed because the available evidence does not identify an authoritative affected/fixed-version range, replacement, or upstream fix. A behavioral code change is also not ready: it would need to preserve provider- and platform-specific default trust-material behavior associated with the selected algorithm, provider, and null-`KeyStore` initialization, which was not exercised by the validation pipeline.

## Question for the maintainers

Is there an authoritative OkHttp upstream issue or release note that confirms whether the `TrustManagerFactory.init(null)` lifecycle in 5.5.0 is intentional and, if it is remediated, identifies the affected and fixed versions?

## Possible next step

If a migration is desirable, please provide or confirm the applicable upstream OkHttp remediation target, if one exists. Without that target, retain the finding as unresolved rather than proposing a version change or behavior-altering patch.
