<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify provenance and intended trust-store behavior for Platform.platformTrustManager

**Repository:** `square/okhttp`  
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

The packaged Platform.platformTrustManager bytecode initializes a TrustManagerFactory with a null KeyStore. The checked rule requires generated-KeyStore evidence for this initialization, while the observed factory acquisition, initialization, and trust-manager extraction occur in order on the same instance. The packet does not confirm the deployed provider, selected trust material, initialization outcome, or a runtime security impact.

## Why I have not prepared a pull request

No PR is ready because the reported implementation source is absent, the resolved artifact owning the packaged class is not identified, and no authoritative upstream remediation is provided. Any change from null initialization or dependency update could alter trust-anchor behavior, which has not been approved or validated on the deployed runtime.

## Question for the maintainers

Which resolved artifact and version supplies the packaged okhttp3.internal.platform.Platform class, and is its null KeyStore initialization intentionally meant to use the platform-default trust store for this application?

## Possible next step

If a migration is desirable, resolve the dependency provenance for the packaged Platform class, confirm whether reliance on the platform-default trust store is intended, and then evaluate an authoritative upstream remediation or alternative only if it preserves the required trust policy.
