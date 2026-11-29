# HTTPS clients accept any server certificate in setupSsl

I noticed that `setupSsl` in `OkHttpClientModule.kt` initialises an `SSLContext` with a trust manager the app defines, whose `checkServerTrusted` does nothing, plus a hostname verifier that returns true. `cachingHttpClient` defaults to `trustAllCerts = true` and no caller or setting changes it, so every client, including the Fever, Google Reader and FreshRSS ones that send passwords, accepts any certificate. RVSec reported that this manager did not come from a `TrustManagerFactory`. I'd expect the platform trust manager, which the existing `else` branch already uses.

I didn't open a pull request because defaulting to platform validation would stop users with self-signed or private-CA servers from connecting, and keeping them working needs an opt-in setting or pinning, which is your design decision.

Is trust-all intended for self-hosted servers? If so, this can simply be closed.

Otherwise I'm happy to send a pull request that validates by default and adds an opt-in override per account.
