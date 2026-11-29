Reason: violation without security impact: documented correct use

RVSec reported that the `KeyManager[]` passed to `SSLContext.init` in `tlsContext` (`shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt`) did not come from a `KeyManagerFactory`. That is true of the source. The array is `arrayOf(keyManager)`, and `keyManager` is the app's own `MtlsKeyManager`, an `X509ExtendedKeyManager` (`ClientCerts.android.kt:71`, `:112`, `:147`). The trust manager in the same call does come from `TrustManagerFactory` (`:155-158`). The `SecureRandom` argument is `null`, which selects the platform default. RVSec did not report that argument.

The key manager is written by hand because the client certificates live in the system `KeyChain`, and `KeyChain.getPrivateKey` hands the TLS stack a key it does not export. Android's `KeyChain` documentation describes this use: an `X509KeyManager` is asked for a private key, and the app answers from `KeyChain` (https://developer.android.com/reference/android/security/KeyChain). `X509ExtendedKeyManager` is documented as the abstract class for applications to extend (https://developer.android.com/reference/javax/net/ssl/X509ExtendedKeyManager).

The manager also does what a `KeyManagerFactory` over a key store cannot do:
- It picks the alias per handshake from the host captured from the socket factory (`:78-85`, `:31-62`).
- It reads the key and chain at handshake time, so a renewed certificate or a revoked grant takes effect on the next connection (`:115-125`).
- It presents no certificate to a host that has no pick, so one gateway's certificate is never sent to another (`:25-30`, `:49-50`).

A factory-built manager would need the key in a `KeyStore` when the context is created. It would then choose by key type and issuer, not by host. The only other route is a factory or provider wrapped around `MtlsKeyManager`, which changes nothing RVSec sees. So every change that satisfies the report would alter which certificate is presented to which gateway, or would only hide the same object.

I found no security impact. Server validation is untouched: the default trust manager is installed through `sslSocketFactory(..., trustManager)` (`:140`). Hostname checking stays with OkHttp. The key manager only supplies a client certificate, and only for hosts the user picked one for. The `TLS` argument to `getInstance` (`:147`) is a negotiating context. Nothing in this report concerns it, so I left it alone.

I made no source edits and ran no build. Outside the repository I only read the two Android documentation pages above. The `KeyChain` page is large and I read only its overview.
