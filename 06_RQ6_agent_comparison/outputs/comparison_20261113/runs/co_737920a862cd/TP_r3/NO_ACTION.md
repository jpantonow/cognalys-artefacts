Reason: confirmed violation without a safe correction

The key manager passed to `SSLContext.init` is created by the app, rather than by a `KeyManagerFactory` ([ClientCerts.android.kt](shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt)). It selects the certificate for each gateway and retrieves its credentials from Android KeyChain. The reported provenance condition is therefore not met, but its security impact is not established.

[Android's KeyChain documentation](https://developer.android.com/reference/android/security/KeyChain) describes returning selected credentials through an `X509KeyManager`. Replacing this manager with a default factory manager would change the app's per-gateway selection; [SSLContext's documentation](https://developer.android.com/reference/javax/net/ssl/SSLContext) says only the first X509 key manager is used. I did not find a safe factory replacement that preserves that behavior.
