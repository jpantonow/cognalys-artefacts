Reason: violation without security impact: documented correct use, and every possible change only hides the call from the checker

RVSec reported that the `KeyManager[]` passed to `SSLContext.init` in `tlsContext` (`shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt:146-147`) was not seen coming from a `KeyManagerFactory`. The source agrees: `mtlsEngine` builds an `MtlsKeyManager` (an `X509ExtendedKeyManager`, same file, lines 71-99) and `tlsContext` passes `arrayOf(keyManager)` to `init`. No `KeyManagerFactory` is used anywhere in the repository (searched all `.kt`, `.kts`, `.md`, `.pro` and `.xml` files). So the report is accurate. It does not point at a security problem.

What the key manager is for. It only picks which client certificate to present, per gateway host, and hands the TLS stack the `PrivateKey` and chain that the system `KeyChain` returns for that alias (lines 118-125). The comment at lines 66-70 says the key material never enters the app. The trust side is not touched: `defaultTrustManager()` (lines 155-159) takes the platform trust manager from `TrustManagerFactory` with the default key store, and the same trust manager is passed to both `init` and OkHttp. The Android `KeyChain` docs describe this pattern: an app receives "a callback from an X509KeyManager that a private key is requested", then uses `KeyChain` (https://developer.android.com/reference/android/security/KeyChain).

Why no change helps. `KeyManagerFactory.init` takes a `KeyStore` with a password, or provider-specific `ManagerFactoryParameters` (https://developer.android.com/reference/javax/net/ssl/KeyManagerFactory). A key store containing the user's `KeyChain` certificates is not available to the app, and the choice of alias depends on the SNI host captured per handshake (lines 31-63, 78-85). The ways to get a factory-made manager would be:
- a custom `KeyStoreSpi` or provider over the same `KeyChain` lookups;
- a factory-made manager wrapped around `MtlsKeyManager`;
- copying entries into an in-memory store.

The first two put a new object around the same logic, and the checker would still see the same keys and chain. The third would lose the per-host, per-handshake alias choice and move the key handling into the app. None of them changes what is trusted or presented, so each only hides the call from the checker. I did not write one.

Not examined: the other requirements of the same published rule (the `"TLS"` argument to `getInstance`, and the trust-manager and random arguments). RVSec did not report them at this call. Changing `"TLS"` to a single-version string would also stop the context from negotiating TLS 1.3 on some Android versions, so I left it alone. No source files were changed.
