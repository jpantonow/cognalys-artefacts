# No action: runtime checker warning on the key lookup in the credential encryption helper

The runtime checker flagged the private `getOrCreateKey` method in `CryptoManager.kt`. It said the observed sequence of keystore calls is not an accepted one. I looked at the code and at the rule it was checked against. I concluded this is a false positive and that no change should go to the maintainers.

What the code does:
- It opens the `AndroidKeyStore` provider and calls `load(null)`.
- It looks the key up with `getEntry(alias, null)`.
- If the key is missing, it creates an AES-256-GCM key through `KeyGenerator` with a `KeyGenParameterSpec`.

This is the pattern the Android documentation describes for Keystore-backed secret keys.

Why the rule doesn't fit:
- The rule models the generic desktop keystore types (JKS, JCEKS, PKCS12 and similar). It requires one of those type names, but `AndroidKeyStore` is not among them.
- It expects a `getKey` call after `load`, with a password that is neither a `String` nor hard-coded. Android Keystore entries have no password. Their protection comes from the hardware or system keystore.
- The code reads the entry with `getEntry` and passes a null protection parameter. That is correct for Android Keystore, and the rule doesn't allow it.

I found no real weakness in the code:
- The key is non-exportable and bound to the keystore.
- GCM with a random IV is required.
- There are no hard-coded secrets.
- `NsAnalyticsCryptoManager.kt` is identical apart from the key alias, so it would produce the same warning for the same reason.

Rewriting the lookup to use `getKey` to satisfy the rule would change working code to fit a rule that doesn't model Android. It would risk behavior regressions for no security benefit. I did not change any code, so I did not run the build.
