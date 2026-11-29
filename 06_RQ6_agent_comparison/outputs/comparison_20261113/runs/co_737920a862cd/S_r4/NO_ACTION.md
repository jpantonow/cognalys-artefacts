# No action: the custom key manager is intended

The checker flagged the function that builds the TLS context for the gateway client. It says the key managers passed to `SSLContext.init` were not seen coming from a `KeyManagerFactory`.

That is true, and it is how the code is meant to work. The client certificate for a gateway (mTLS) lives in the Android system store (`KeyChain`), and the private key never enters the app. `MtlsKeyManager` is an `X509ExtendedKeyManager` that:

- picks the certificate alias for the host being handshaken (the SNI host captured by the socket factory), and
- asks `KeyChain` for the key and chain on the handshake thread.

A `KeyManagerFactory` can't do either of these. The `KeyStore` it wraps needs the key and chain up front and has no per-host choice. The `KeyChain` keys are only reachable through `KeyChain.getPrivateKey` and `KeyChain.getCertificateChain`, not through a loadable `KeyStore`. A gateway with no pick must also present no certificate, which `chooseClientAlias` returning null already does.

The default key manager and `KeyManagerFactory` are for the common case of a keystore the app can load. Here that would mean exporting or copying key material, or losing the per-host selection and the live reload when a certificate changes. Both would be worse than what the code does now.

The trust side is correct: the trust manager comes from `TrustManagerFactory` with the system default. The context is created with `SSLContext.getInstance("TLS")`, and nothing weakens certificate or hostname checks. So I don't see a security or correctness problem, and no code change is worth proposing. An issue would only ask the maintainers to look at something that was done on purpose. I didn't build or change anything.
