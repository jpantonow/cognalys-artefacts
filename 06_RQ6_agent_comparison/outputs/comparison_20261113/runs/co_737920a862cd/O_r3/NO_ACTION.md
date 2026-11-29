# No action needed for the client certificate key manager

The Android gateway client intentionally supplies a custom `X509ExtendedKeyManager` to select a client certificate by host. Its callbacks retrieve the selected alias's private key and certificate chain through Android's `KeyChain`. This follows the [documented KeyChain integration](https://developer.android.com/reference/android/security/KeyChain) with TLS key manager callbacks.

[`SSLContext.init`](https://developer.android.com/reference/javax/net/ssl/SSLContext#init(javax.net.ssl.KeyManager[],%20javax.net.ssl.TrustManager[],%20java.security.SecureRandom)) accepts key managers directly; they do not have to originate from a `KeyManagerFactory`. Server certificate validation still uses the platform trust manager obtained from `TrustManagerFactory`, and the engine leaves OkHttp's hostname verification enabled. The reported factory provenance alone does not establish a defect, so no code change or issue is warranted.

No source files were changed. No build or tests were run for this assessment.
