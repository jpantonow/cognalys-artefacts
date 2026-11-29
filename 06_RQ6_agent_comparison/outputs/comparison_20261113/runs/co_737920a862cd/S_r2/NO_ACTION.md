# No action

The runtime checker's report is that the key managers passed to the TLS context in the gateway engine's client-certificate code (`ClientCerts.android.kt`) did not come from a `KeyManagerFactory`. I read the code, and I don't think the maintainers need a PR or an issue.

The key manager is a custom `X509ExtendedKeyManager` (`MtlsKeyManager`). That is on purpose. It has to pick the client certificate per gateway host, and the private key and chain come from Android's system store through `KeyChain`. That store doesn't expose a `KeyStore`, and the key material is non-exportable and never enters the app. A `KeyManagerFactory` can only be built from a `KeyStore` or from a provider's own parameters, so it can't wrap `KeyChain` or choose an alias per host. The usual rule behind this check exists to stop apps from writing weak custom managers that skip validation. This one doesn't do that.

- It only supplies the client's own certificate. It never validates the server's certificate.
- Server validation stays with the platform's default `X509TrustManager`, which comes from `TrustManagerFactory`.
- If no alias matches the host, it presents no certificate, so gateways without client-certificate auth behave as before.

Switching to a factory-built manager would drop the per-host alias selection and the `KeyChain` integration. Those are the whole feature (the "Client certificates (mTLS)" item in `docs/ROADMAP.md`). Adding a code comment just to quiet a checker would also be noise.

So I'm not sending a change. If the maintainers want to see this report, the right fix is to treat the finding as a known false positive for this class.
