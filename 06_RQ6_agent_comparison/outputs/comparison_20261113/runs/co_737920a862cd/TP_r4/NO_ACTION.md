Reason: violation without security impact

The key manager passed to `SSLContext.init` is constructed by the app rather than returned by a `KeyManagerFactory`. It selects a certificate for the gateway host and obtains its key and certificate chain from Android's KeyChain (`shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt:71-98,112-147`).

Passing a custom key manager is supported by the API; the [Java security guide](https://docs.oracle.com/en/java/javase/26/security/security-developer-guide.pdf) demonstrates a custom `X509ExtendedKeyManager` for alias selection. The reported origin of the manager alone does not establish a security impact. Replacing it with a default factory manager would change the app's per-gateway certificate selection, which is documented in `docs/ROADMAP.md:323`. No equivalent factory-produced manager preserving that selection was identified.
