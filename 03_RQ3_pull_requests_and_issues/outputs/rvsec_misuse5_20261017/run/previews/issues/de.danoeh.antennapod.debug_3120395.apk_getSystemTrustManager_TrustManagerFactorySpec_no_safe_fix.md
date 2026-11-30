<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify whether BackportTrustManager should preserve init(null) platform-default trust-store semantics

**Repository:** `AntennaPod/AntennaPod`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getSystemTrustManager`
- **Class:** `de.danoeh.antennapod.net.ssl.BackportTrustManager`
- **File:** `net/ssl/src/main/java/de/danoeh/antennapod/net/ssl/BackportTrustManager.java`
- **Specification:** `TrustManagerFactorySpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`create()` calls `getSystemTrustManager(null)`, and that value flows directly to `TrustManagerFactory.init(keystore)`. The analyzed rule requires generated-KeyStore evidence for `init(KeyStore)`, which a literal `null` does not provide. The `getInstance` → `init` → `getTrustManagers` ordering was found conformant. This report does not confirm a runtime security impact.

## Why I have not prepared a pull request

No source-backed, provider-neutral explicit `KeyStore` replacement is available that is established to preserve `init(null)`'s documented platform-default trust-store behavior. An empty or independently loaded KeyStore is not known to be equivalent and could alter platform trust anchors or the composite manager's custom-certificate path. Runtime behavior across supported Android/provider combinations has also not been validated.

## Question for the maintainers

Should `BackportTrustManager.getSystemTrustManager` continue to pass `null` to `TrustManagerFactory.init` to request the platform default trust store, or is changing the trust-anchor source to satisfy the generated-KeyStore requirement acceptable?

## Possible next step

If a migration is desirable, confirm the intended trust-store policy in response to the question above. If an explicit replacement is acceptable, identify its required trust-anchor source and validate initialization, certificate validation, hostname verification, and actual TLS behavior on supported Android/provider combinations and both client integrations before preparing a change.
