# No action: runtime checker warning on the key lookup helper

A runtime checker for Java crypto API usage flagged the private `getOrCreateKey` helper in `CryptoManager.kt`. It said the observed sequence of keystore calls was not one its usage model accepts. It did not say which call it objected to.

I read the code. I could not find a defect, and I don't think a change should be sent to the maintainers.

The helper does the following:

- It gets the `AndroidKeyStore` instance and calls `load(null)`. This is the documented initialisation for that provider.
- It calls `getEntry(alias, null)` and casts the result to a secret key entry. The null protection parameter is correct, because Android keystore keys are not password protected.
- If no entry exists, it generates an AES-256 GCM key through the keystore-backed key generator. The key purposes, block mode, padding and randomized-encryption requirement are all set, and the key never leaves the keystore.

This matches the pattern in the Android developer documentation. The calls are in the expected order, and a missing alias is handled by the null fallback.

The most likely cause is that the checker's model of the keystore API is stricter than the Android provider needs. It may expect an alias-existence check before the entry lookup, or a particular `load` overload. Adding an alias check would only add a second call and a small race window between the check and the lookup. It would not make anything more secure.

The same code appears in `NsAnalyticsCryptoManager.kt`, so the warning applies to both and the reasoning is the same.

I made no code changes and did not run the build, since nothing was modified.
