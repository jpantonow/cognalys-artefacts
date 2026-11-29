# No change needed for client certificate selection

The gateway intentionally supplies a custom key manager that selects the client certificate saved for the destination host and retrieves its private key and certificate chain from Android's KeyChain. Android documents this [KeyChain callback pattern](https://developer.android.com/reference/android/security/KeyChain). The [SSLContext initialization API](https://developer.android.com/reference/javax/net/ssl/SSLContext) accepts supplied key managers; they do not have to come from a KeyManagerFactory.

Server certificate verification still uses the platform's default trust manager. The absence of a factory-created client key manager does not establish a security defect, so this finding warrants neither a patch nor an issue.

No source files were changed. Builds and tests were not run.
