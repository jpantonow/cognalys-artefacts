# No action: the client-certificate key manager is meant to be hand-written

The runtime checker flagged the TLS context built in `ClientCerts.android.kt`. It saw the key managers passed to `SSLContext.init` and did not see them come from a `KeyManagerFactory`.

That observation is correct, and it is intentional. The key manager here is `MtlsKeyManager`, a small `X509ExtendedKeyManager`. It picks the certificate alias for the host being handshaken. It reads the private key and chain from the system `KeyChain` at handshake time, so the key material never enters the app.

A `KeyManagerFactory` can't do this job. It builds its managers from a `KeyStore` or from key-store builder parameters. The user's key sits behind `KeyChain` and can't be exported into a `KeyStore`, so a factory has nothing to read it from. A factory-built manager also couldn't choose a certificate per gateway host or start presenting a new certificate without a rebuild. A custom `X509ExtendedKeyManager` is the approach Android's `KeyChain` documentation and OkHttp's client-certificate examples describe for system-held keys.

The code is otherwise sound:

- The trust side uses `TrustManagerFactory` with the default algorithm and the platform trust store, and nothing is weakened.
- There is no custom hostname verifier and no trust-all manager.
- A host with no matching alias sends no certificate.
- A new context is created on each certificate change, so sessions made with an old certificate are not resumed.

Changing this to satisfy the checker would mean giving up per-host selection or exporting key material, and either is worse. I'm not proposing a code change or opening an issue. The finding looks like a false positive of a rule that assumes every key manager comes from a factory.
