<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Reported finding

expecting one of {SHA-256, SHA-384, SHA-512} but found MD5.

## Confirmed cause

AccessPointsAdapterData.calculateChildType() violates the supplied MessageDigest CrySL Get predicate because line 67 passes the exact literal "MD5" to MessageDigest.getInstance. The source otherwise performs update(byte[]) followed by digest(); no invalid-key, IV, null-value, or runtime-state cause is evidenced.

## Confirmed facts

- The exact literal "MD5" violates the supplied CrySL Get allowlist, which permits only SHA-256, SHA-384, and SHA-512.
- The observed sequence is Get("MD5"), update(packageName.toByteArray()), then digest(); the confirmed violation is the Get algorithm predicate, not event order.
- MD5 is a standard Java MessageDigest algorithm name according to Oracle, so the input does not establish that getInstance("MD5") is invalid or that it threw at runtime.
- AccessPointsAdapterData converts the locally generated digest bytes through contentHashCode(), passes the resulting Int to type(), and assigns the mapped size to MainContext.INSTANCE.configuration.size.
- GraphWrapper.calculateGraphType() and size() implement the same package-name to MD5 to contentHashCode to TYPE1/TYPE2/TYPE3 discriminator pattern; ChannelGraph uses that result to assign configuration.size.
- app/build.gradle.kts declares the resolved application IDs com.vrem.wifianalyzer and com.vrem.wifianalyzer.BETA.
- The supplied evaluated mappings establish com.vrem.wifianalyzer to TYPE1 and com.vrem.wifianalyzer.BETA to TYPE3 under the current MD5/contentHashCode projection.
- TYPE2 is accepted by both type functions but is marked unmapped_accepted_branch. TYPE4 is a fallback-or-negative constant, and GraphWrapperTest establishes that size(TYPE4) produces SIZE_MIN.

## Unsupported hypotheses

- No concrete runtime exception, invalid key, IV problem, null value, provider failure, or invalid runtime state is supplied. runCatching only shows that a failure would return TYPE1.
- The evidence does not establish authentication, adversarial integrity, signature, credential, protocol, or other concrete security-sensitive use of the digest.
- The evidence does not establish which package identity, distribution, or legacy client, if any, is represented by TYPE2.
- Replacing MD5 with an allowed digest while retaining TYPE1, TYPE2, and TYPE3 would not preserve the proven MD5-derived TYPE1 and TYPE3 values.
- No backend, remote expected digest, persisted digest contract, public digest API, or external protocol digest contract is supplied.

## Missing evidence

- Maintainer confirmation of the intended package identity or distribution mapping for TYPE2 and whether it must retain SIZE_MAX behavior.
- Confirmation that no deployed or supported application identity beyond the two IDs declared in app/build.gradle.kts requires an accepted branch.
- Runtime details, if a runtime failure is being alleged: device/API level, provider information, exception class and message, and package name at failure.
- Authorization to change unknown application identities from any historical TYPE2 outcome to the existing SIZE_MIN fallback behavior.

## Predicate assessment

### `Get` — violated

app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt:67 contains MessageDigest.getInstance("MD5"). The supplied CrySL rule allows only "SHA-256", "SHA-384", or "SHA-512" at Get; MD5 is absent from that set.

### `UpdateByteArray` — confirmed

AccessPointsAdapterData.kt:67-72 places update(MainContext.INSTANCE.mainActivity.packageName.toByteArray()) and digest() in the same with(MessageDigest.getInstance("MD5")) receiver block, with update preceding digest(). Oracle documents MessageDigest.update(byte[]): https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html.

### `DigestNoInput` — confirmed

AccessPointsAdapterData.kt:72 invokes digest() after the update call at lines 68-71 within the same MessageDigest receiver block. Oracle documents MessageDigest.digest(): https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** A review-only direct identity mapping can preserve the two declared variants and use the existing negative branch for unknown identities, but publication requires confirmation that TYPE2 is not a supported legacy or distribution mapping. Digest substitution is unsafe because the accepted scalar constants are MD5-derived.

- AccessPointsAdapterData.calculateChildType() hashes MainContext.INSTANCE.mainActivity.packageName, projects the digest with contentHashCode(), and passes the scalar to type().
- GraphWrapper.calculateGraphType() repeats the same package identity to MessageDigest to contentHashCode discriminator shape.
- app/build.gradle.kts declares com.vrem.wifianalyzer and com.vrem.wifianalyzer.BETA, and evaluated_input_mappings establishes their current TYPE1 and TYPE3 projections.
- constant_roles marks TYPE2 as unmapped_accepted_branch and TYPE4 as fallback_or_negative.

## Forward compatibility

**Status:** `regression_risk`

The existing getInstance calls omit a provider, and Oracle documents provider selection through registered providers rather than a pinned provider implementation: https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html and https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html. Direct package-identity handling could preserve the two repository-proven outcomes, base ID to TYPE1 and debug ID to TYPE3. However, TYPE2 remains an unexplained accepted branch, so an unknown-identity fallback may alter legacy behavior.

**Strategy:** Do not substitute another digest or pin a provider. For maintainer review, replace the digest-based runtime discriminator with one shared application-identity mapping that preserves the two build IDs proven in app/build.gradle.kts. Keep TYPE2 and TYPE4 behavior explicit. Only route identities not proven by repository evidence to the existing SIZE_MIN negative behavior after maintainers confirm that this does not retire a required TYPE2 distribution mapping.

## External sources

- [Crypto-API-Rules MessageDigest CrySL rule](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The Get event permits only SHA-256, SHA-384, or SHA-512 algorithm arguments.
- [Oracle Java Security Standard Algorithm Names (Java SE 17)](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — MD5 is a standard Java MessageDigest algorithm name; its presence does not establish an invalid Java algorithm name or a runtime exception.
- [Oracle MessageDigest API (Java SE 26)](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest defines getInstance(String), update(byte[]), and digest(); getInstance without a provider obtains an implementation of the named algorithm.
- [Oracle Java Cryptography Architecture Reference Guide (Java SE 26)](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — A getInstance call without an explicit provider searches registered providers rather than pinning a provider implementation.
