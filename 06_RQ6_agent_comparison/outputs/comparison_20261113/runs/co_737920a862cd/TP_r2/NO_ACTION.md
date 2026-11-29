Reason: confirmed violation without a safe correction: impact not confirmed

The Android gateway code passes its own key manager to `SSLContext.init`. It selects the certificate saved for each gateway and obtains its private key and chain from Android's KeyChain ([ClientCerts.android.kt](shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt)). That manager does not come from a `KeyManagerFactory`.

Android documents using KeyChain credentials in key manager callbacks and remembering a selected alias ([KeyChain documentation](https://developer.android.com/reference/android/security/KeyChain)). Replacing the manager with a factory-produced one could change which certificate is presented, and I found no documented factory path that preserves this per-gateway selection. A security impact from the manager's origin was not established, so no change is proposed.
