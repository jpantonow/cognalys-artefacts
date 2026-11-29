# Certificates are never checked in OkHttpClient setupSsl

In `setupSsl` (OkHttpClientModule.kt), `cachingHttpClient` defaults to `trustAllCerts = true`. That default installs an `X509TrustManager` whose `checkServerTrusted` does nothing, plus a hostname verifier that accepts every host. Neither `ProviderAPI` (Fever, FreshRSS and Google Reader accounts) nor `provideOkHttpClient` overrides it. So every HTTPS connection is accepted without validation, including account connections that send HTTP Basic credentials. RVSec flagged the `SSLContext.init` call because this trust manager is the app's own class and did not come from a `TrustManagerFactory`. The `platformTrustManager()` branch already exists but is never reached.

I didn't open a pull request because switching the default to platform validation would stop connections to self-hosted servers with self-signed certificates. The code has a `@SuppressLint` on this manager and no user setting that controls it, so I can't tell whether it is intentional.

Is trusting all certificates intended for self-signed servers? If so, would you accept an opt-in per-account setting or certificate pinning in its place? The issue can simply be closed if the current behaviour is intentional.

Otherwise I'm happy to send a pull request for whichever option you prefer.
