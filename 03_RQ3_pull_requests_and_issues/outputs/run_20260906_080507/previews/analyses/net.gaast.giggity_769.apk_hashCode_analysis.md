<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hashCode`

**Project:** `net.gaast.giggity_769.apk`  
**Class:** `net.gaast.giggity.Schedule$Item`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of {SHA-256, SHA-384, SHA-512} but found MD5.

## Confirmed cause

Schedule.Item.hashCode() invokes java.security.MessageDigest.getInstance("MD5"), and MD5 is outside the verified MessageDigestSpec allow-list.

## Confirmed facts

- net.gaast.giggity.Schedule.Item.hashCode() explicitly constructs a java.security.MessageDigest using the literal algorithm name "MD5".
- hashCode() feeds getUrl().getBytes() to the digest via update(byte[]), completes the digest with digest(), takes bytes 0 through 3 of the resulting byte array with ByteBuffer.wrap(raw, 0, 4).getInt(), and returns that int.
- Schedule.Item.getUrl() constructs its string from the enclosing Schedule URL, a "#" separator, and getGuid(); getGuid() returns guid when non-null and otherwise returns id.
- The target method has a receiver-specific source sequence of MessageDigest.getInstance("MD5"), update(byte[]), then digest().
- The target method catches NoSuchAlgorithmException and returns super.hashCode() on that exception path.
- Schedule.Item.compareTo(Item) invokes hashCode() on both compared items only after their start times and titles compare equal.
- The verified MessageDigest specification applies to java.security.MessageDigest and permits only SHA-256, SHA-384, or SHA-512 for its factory-algorithm predicate.
- The MD5 algorithm literal violates the verified specification's factory-algorithm allow-list.
- The returned value is a 32-bit value derived from four bytes of digest output, not the complete MD5 digest.
- Schedule.Item implements Serializable, but the supplied evidence does not establish that Item instances or this computed hash value are serialized or persisted.

## Unsupported hypotheses

- A lexical caller snippet assigns item.hashCode() << 1 to an int and passes that int both as an Intent extra and as the requestCode to PendingIntent.getBroadcast; the supplied caller evidence does not resolve item to Schedule.Item or resolve the invocation target.

## Missing evidence

- Whether the supplied repository revision is the exact revision analyzed by the detector and which exact CrySL rule revision and scanner version produced the report.
- Whether hashCode() executes in production, the concrete URL/guid-or-id values and byte encoding used at runtime, and the returned values for relevant items.
- Whether the lexical Reminder.java calls resolve to Schedule.Item.hashCode() and whether their values reach notification, alarm, PendingIntent, cancellation, or update operations in active paths.
- Whether any current or previous release persists, serializes, transmits, exports, or otherwise relies on the MD5-derived int as a stable identifier.
- Whether Schedule.Item has equality behavior or relevant mutable state elsewhere that affects the required hashCode/equals relationship.
- Whether schedule URL, guid, or id inputs are attacker-controlled and whether an identifier collision has an attacker-relevant consequence.

## Predicate assessment

### `Factory receiver resolves to java.security.MessageDigest.` — confirmed

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001. Schedule.java explicitly imports java.security.MessageDigest, and the target method calls MessageDigest.getInstance("MD5").

### `algorithm in {"SHA-256", "SHA-384", "SHA-512"}.` — violated

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001, SPEC-001. The source supplies the literal "MD5", while the verified specification defines the listed three allowed algorithm values.

### `Modeled event order is Get followed by update+ and digest().` — confirmed

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001, SPEC-001. The source orders getInstance("MD5"), update(byte[]), and digest() on the local md5 receiver; this matches the specification's update-then-digest branch.

### `Offset/length range and positivity predicates for update(byte[], offset, len).` — confirmed

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001. The target invokes the one-argument update(byte[]) overload, so the specification's offset/length predicates are not used by this call.

### `Output-buffer range and positivity predicates for digest(byte[], offset, len).` — confirmed

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001. The target invokes no-argument digest(), so the output-buffer offset/length predicates are not used by this call.

### `The target method is reachable in a deployed runtime with the reported algorithm value.` — unknown

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001, WEB-002. The source provides executable call paths and Android documents MD5 availability, but no runtime trace or deployment reproduction was supplied.

### `The derived int is used for authentication, integrity verification, password storage, signature verification, or key derivation.` — unknown

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001, SPEC-001. No such use appears in the examined target implementation, but the supplied consumer inventory is incomplete and the specification does not classify digest purpose.

### `hashCode() is consistent with the application's equality semantics.` — unknown

MessageDigest.getInstance("MD5"). Evidence IDs: SRC-001, WEB-003. The examined class overrides hashCode() but does not declare an equals(Object) override in the supplied source. The general Object contract does not establish application-specific behavior or all state-change conditions.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Apply the authorized hashCode-override migration: eliminate MessageDigest rather than substituting another governed digest, and use an idiomatic non-cryptographic int hash over the same live data currently represented by getUrl() (Schedule URL and guid-or-id). Preserve the override signature and int result while treating any changed exact integer values as a compatibility item requiring the specified consumer and persistence review.

- net.gaast.giggity.Schedule.Item.hashCode() explicitly constructs a java.security.MessageDigest using the literal algorithm name "MD5".
- hashCode() feeds getUrl().getBytes() to the digest via update(byte[]), completes the digest with digest(), takes bytes 0 through 3 of the resulting byte array with ByteBuffer.wrap(raw, 0, 4).getInt(), and returns that int.
- Schedule.Item.getUrl() constructs its string from the enclosing Schedule URL, a "#" separator, and getGuid(); getGuid() returns guid when non-null and otherwise returns id.
- The target method catches NoSuchAlgorithmException and returns super.hashCode() on that exception path.
- The verified MessageDigest specification applies to java.security.MessageDigest and permits only SHA-256, SHA-384, or SHA-512 for its factory-algorithm predicate.
- The MD5 algorithm literal violates the verified specification's factory-algorithm allow-list.
- The returned value is a 32-bit value derived from four bytes of digest output, not the complete MD5 digest.
- Schedule.Item implements Serializable, but the supplied evidence does not establish that Item instances or this computed hash value are serialized or persisted.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-005, C-007, C-008, C-009, C-011

**Strategy:** Apply the authorized hashCode-override migration: eliminate MessageDigest rather than substituting another governed digest, and use an idiomatic non-cryptographic int hash over the same live data currently represented by getUrl() (Schedule URL and guid-or-id). Preserve the override signature and int result while treating any changed exact integer values as a compatibility item requiring the specified consumer and persistence review.

## External sources

- [primary](https://raw.githubusercontent.com/Wilm0r/giggity/master/app/src/main/java/net/gaast/giggity/Schedule.java) — The current upstream source explicitly imports java.security.MessageDigest. Schedule.Item.hashCode() calls MessageDigest.getInstance("MD5"), updates it with getUrl().getBytes(), and returns an int assembled from the first four bytes of the resulting digest. getUrl() constructs a value from the schedule URL, '#', and guid (or id if guid is null). The source also invokes hashCode() from Item.compareTo(Item) when compared items have equal start times and titles.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents java.security.MessageDigest and lists MD5 as available from Android API level 1.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html) — The Object.hashCode contract requires equal objects to have equal hash codes, permits unequal objects to share a hash code, and does not require stability across separate application executions.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/Serializable.html) — Implementing Serializable enables Java serialization; serialization compatibility depends on serialization form and serial-version rules.
- [official](https://developer.android.com/reference/android/app/NotificationManager.html) — Android notification posting uses notification identity such that posting another notification with the same ID replaces the prior notification.
- [official](https://developer.android.com/reference/android/app/PendingIntent) — PendingIntent factory APIs accept an int requestCode, and matching pending intents may resolve to the same operation, including across a killed process.
