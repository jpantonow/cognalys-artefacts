<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `CertReq`

**Project:** `systems.sieber.droid_scep_7.apk`  
**Class:** `systems.sieber.droid_scep.ScepClient`  
**Specification:** `KeyPairGeneratorSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

invalid key size for algorithm RSA

## Confirmed cause

The finding matches the rule's documented known false-positive shape: the RSA initialize(int) key-size fact is dynamically supplied from runtime application restrictions or a UI selection, so static extraction/correlation does not prove that a disallowed key size executes. The source-level constraint failure alleged by the detector is therefore not confirmed.

## Confirmed facts

- ScepClient.CertReq creates a java.security.KeyPairGenerator for the literal RSA algorithm, initializes it with isKeyLen, and invokes genKeyPair on that generator.
- The verified KeyPairGenerator specification governs java.security.KeyPairGenerator and requires Get, Init, Gen order; for RSA integer initialization it permits key sizes 3072 and 4096.
- The source establishes the required Get–Init–Gen sequence and RSA algorithm selection for the ScepClient.CertReq generator usage.
- The concrete key-size value passed to ScepClient.CertReq is not established by the supplied source because the two supplied caller paths obtain it from runtime configuration or UI selection.
- The generated key pair is consumed to create and sign a self-signed certificate and CSR, enroll with the SCEP client, and return or serialize the private key depending on the enrollment result.
- The supplied source does not establish which provider is selected at runtime for the RSA generator.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete integer value reaches ScepClient.CertReq.isKeyLen for each relevant runtime configuration and UI selection?
- Which provider and provider version does the runtime select for KeyPairGenerator.getInstance("RSA")?
- Does the selected provider accept the executed RSA key size on each supported Android/runtime target?
- Do the omitted spinner resources and managed-configuration declarations constrain every possible isKeyLen value to 3072 or 4096?

## Predicate assessment

### `The key-pair generator usage is an instance of the governed type java.security.KeyPairGenerator.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. ScepClient imports java.security.KeyPairGenerator, obtains keyGen through KeyPairGenerator.getInstance("RSA"), and invokes initialize and genKeyPair on keyGen. The verified specification governs this type.

### `The selected KeyPairGenerator algorithm is in the rule allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal "RSA" to KeyPairGenerator.getInstance, and the specification allowlist includes RSA.

### `The generator execution order is Get, then Init, then Gen on keyGen for any path that reaches genKeyPair in ScepClient.CertReq.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source creates keyGen with getInstance("RSA"), then calls keyGen.initialize(isKeyLen), then assigns keyGen.genKeyPair() to keyPair in that lexical order. These calls use the same local receiver, and the specification requires this order.

### `The integer key-size argument used to initialize the RSA generator is one of the specification-permitted RSA values, 3072 or 4096.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, SPEC-001. The applicable initialization is initialize(int), but its argument is the CertReq parameter isKeyLen rather than a constant. The supplied callers derive this value from application restrictions or a selected spinner item, and no supplied evidence fixes the resulting value for executions.

### `The runtime-selected provider supports RSA generation with the integer key-size argument supplied to initialize.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source uses the one-argument getInstance("RSA") overload and does not name a provider. Provider selection and its accepted sizes depend on the runtime environment and the runtime isKeyLen value.

### `The generatedKeypair[keyPair, RSA] assurance defined by the specification is established for this usage.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes the required API type, RSA algorithm, and Get–Init–Gen order, but compliance with the applicable RSA integer-size constraint is not established because isKeyLen has no fixed supplied value. Therefore the specification assurance cannot be established from the supplied evidence.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the key-generation implementation for this finding. Any future reassessment should use the exact analyzer/rule-pack version and trace plus the checked-in configuration/resource values that constrain the runtime key-size inputs, rather than treating this constraint report as proof that an invalid RSA size executes.

- ScepClient.CertReq creates a java.security.KeyPairGenerator for the literal RSA algorithm, initializes it with isKeyLen, and invokes genKeyPair on that generator.
- The verified KeyPairGenerator specification governs java.security.KeyPairGenerator and requires Get, Init, Gen order; for RSA integer initialization it permits key sizes 3072 and 4096.
- The source establishes the required Get–Init–Gen sequence and RSA algorithm selection for the ScepClient.CertReq generator usage.
- The concrete key-size value passed to ScepClient.CertReq is not established by the supplied source because the two supplied caller paths obtain it from runtime configuration or UI selection.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Do not alter the key-generation implementation for this finding. Any future reassessment should use the exact analyzer/rule-pack version and trace plus the checked-in configuration/resource values that constrain the runtime key-size inputs, rather than treating this constraint report as proof that an invalid RSA size executes.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` generates asymmetric key pairs; unsupported integer sizes are documented through `InvalidParameterException`; and explicit initialization is recommended over provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — RSA key size is modulus length; the RSA generation description specifies a minimum and multiple-of-eight requirement, and the platform support baseline includes 1024, 2048, 3072, and 4096 bits.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — Encodable keys generally use X.509/PKCS#8 standard encodings, and `KeyFactory` converts between keys and key specifications.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyFactory.html) — `KeyFactory` supports conversions to and from key specifications including encoded key specifications.
- [official](https://developer.android.com/reference/java/security/KeyPairGenerator) — Android documents RSA `KeyPairGenerator` support from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule is scoped to `java.security.KeyPairGenerator`, declares Get/Init/Gen event shapes, requires `Get, Init, Gen`, and defines the stated algorithm, size, and parameter predicates.
