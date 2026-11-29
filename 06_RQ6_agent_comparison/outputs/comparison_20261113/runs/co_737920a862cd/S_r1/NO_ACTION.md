No report or change is needed.

The runtime checker flagged that the key managers passed to `SSLContext.init` in `tlsContext` (in `ClientCerts.android.kt`) did not come from a `KeyManagerFactory`. That is correct, and it is intended.

The app takes the client certificate for each gateway from the system store (`KeyChain`). The certificate is chosen per host, and the private key is never copied into the app. A `KeyManagerFactory` can only wrap a `KeyStore` the app can read, and the keys in `KeyChain` aren't in one. So the app has its own `MtlsKeyManager`, an `X509ExtendedKeyManager`. It picks the alias from the SNI host and hands the store's `PrivateKey` straight to the TLS stack. Passing a custom key manager to `SSLContext.init` is a supported use of the API.

The trust side does use the platform factory (`TrustManagerFactory` with the default algorithm), so server certificate validation is unchanged.

Making the warning go away would mean wrapping `MtlsKeyManager` in a custom `KeyManagerFactory` provider. That adds code and a security-provider registration, with no security gain, only to satisfy the checker. I did not change any code.
