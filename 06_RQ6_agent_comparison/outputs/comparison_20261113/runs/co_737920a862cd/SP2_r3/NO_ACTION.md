Reason: violation without security impact: documented correct use, and every possible change would only hide the call from the checker.

RVSec reported that the `KeyManager[]` passed to `SSLContext.init` in `tlsContext` (`shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt`) did not come from a `KeyManagerFactory`. That is accurate: `tlsContext` is called from `mtlsEngine` with `MtlsKeyManager`, the app's own `X509ExtendedKeyManager`. So the violation is real, but it has no security impact here and I found no change worth sending.

Why the code is the documented use:
- Android's `KeyChain` documentation describes the intended flow as a callback from an `X509KeyManager` that a private key is requested, then `choosePrivateKeyAlias`, then `getPrivateKey` and `getCertificateChain` to return the credentials (https://developer.android.com/reference/android/security/KeyChain). `MtlsKeyManager` does this.
- The key stays in the system store. The class comment says the `PrivateKey` is only handed to the TLS stack, and `KeyChain.getPrivateKey` is called from the handshake thread.
- `chooseClientAlias` presents a certificate only when the user picked an alias for the handshake's host. It returns null otherwise, and `chooseServerAlias` returns null.
- The trust side is untouched. The trust managers come from `TrustManagerFactory` with the platform default store, so certificate validation is not weakened.

Why no change helps:
- `KeyManagerFactory.init` takes a `KeyStore` of key material (https://developer.android.com/reference/javax/net/ssl/KeyManagerFactory). The system store's keys are not exposed as one, and the per-host alias choice made from the captured hostname would be lost.
- Wrapping `MtlsKeyManager` in a factory or provider of the app's own, or copying its entries into a store built at run time, would hand the same key manager to the same call. RVSec would see a different call path but the app would trust and present exactly what it does now.

The other checks on this context (the `"TLS"` protocol string, the null `SecureRandom`) were not part of this report. I did not change them, and I did not pin the context to one version, since that would turn off TLS 1.3.

I made no source edits, and the working tree is unchanged. I did not run the build, as there is no change to build.
