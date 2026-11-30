<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Confirm the resolved OkHttp artifact supplying Platform.platformTrustManager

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

The reported method obtains a TrustManagerFactory, initializes it with a null KeyStore, and reads its trust managers. Under the verified rule, init(KeyStore) requires generated-KeyStore evidence; a null argument cannot provide that predicate, although the normal lifecycle order is satisfied. A null KeyStore requests the platform default trust store, whose loading was not observed by the rule.

## Why I have not prepared a pull request

No safe change is ready because the artifact and version supplying the reported class are unresolved, and no authoritative upstream remediation identifies an affected OkHttp version or a fixed upgrade target. Replacing null initialization with an explicit KeyStore could also change the platform-default trust anchors used by TLS consumers, with compatibility and trust-policy effects not established by the available evidence.

## Question for the maintainers

Can you identify the resolved artifact and version that contributes okhttp3.internal.platform.Platform to the analysed APK?

## Possible next step

If a migration is desirable, resolve the APK dependency graph to confirm ownership of the reported class. Then assess whether the confirmed artifact has a supported upstream remediation; absent that, evaluate any trust-store change only with explicit confirmation that the intended trust-anchor behavior is preserved.
