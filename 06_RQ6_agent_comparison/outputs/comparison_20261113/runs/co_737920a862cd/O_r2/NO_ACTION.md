# No change needed for client certificate key management

The TLS context intentionally uses a custom X509ExtendedKeyManager to select the client certificate saved for a gateway host. Its callbacks retrieve the private key and certificate chain from Android KeyChain using the alias chosen through the system certificate picker. This follows Android's documented [KeyChain integration](https://developer.android.com/reference/android/security/KeyChain).

[SSLContext.init](https://developer.android.com/reference/javax/net/ssl/SSLContext#init(javax.net.ssl.KeyManager[],%20javax.net.ssl.TrustManager[],%20java.security.SecureRandom)) accepts application-supplied key managers; they do not have to come from a KeyManagerFactory. Server certificate validation still uses the platform TrustManagerFactory, and OkHttp's hostname verification is not overridden. The absence of a key manager factory does not establish a defect, so no pull request or issue is warranted.
