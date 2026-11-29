# No action needed for client certificate key management

The Android TLS setup deliberately supplies a custom `X509ExtendedKeyManager` to `SSLContext.init`. It selects the client certificate alias configured for the gateway host and retrieves its private key and certificate chain through Android's `KeyChain`. This supports the app's per-gateway client certificate selection.

`SSLContext.init` accepts key manager implementations directly; they do not have to come from a `KeyManagerFactory`. Android's [KeyChain documentation](https://developer.android.com/reference/android/security/KeyChain) describes returning credentials through key manager callbacks, and the [SSLContext documentation](https://developer.android.com/reference/javax/net/ssl/SSLContext#init(javax.net.ssl.KeyManager[],%20javax.net.ssl.TrustManager[],%20java.security.SecureRandom)) permits supplying those managers. Server certificate validation still uses the platform default trust manager.

The reported factory provenance does not establish a defect in this setup, so no pull request or issue is warranted. No source files were changed, and no build was run.
