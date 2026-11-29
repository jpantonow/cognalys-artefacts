# HTTP client accepts any TLS certificate in setupSsl

RVSec reported that the `TrustManager[]` passed to `SSLContext.init` in `setupSsl` (OkHttpClientModule.kt) holds an app-defined manager that did not come from a `TrustManagerFactory`. That manager is a `X509TrustManager` whose `checkServerTrusted` does nothing, and the hostname verifier is set to `hostnameVerifier { _, _ -> true }`. `cachingHttpClient` defaults `trustAllCerts` to `true`, and no caller passes `false`. So the shared client and the Fever, Google Reader and FreshRSS clients never validate server certificates. The Google Reader login sends the account password over these connections.

I didn't open a pull request because using the platform trust manager would stop connections to servers with self-signed certificates. The code looks deliberate (`@SuppressLint("CustomX509TrustManager")`), and I couldn't tell from the repository whether users depend on it.

Is accepting every certificate intentional, for example for self-hosted servers? If so, this can simply be closed. Otherwise I'm happy to send a patch that validates certificates by default, with an opt-in setting for self-signed servers if you want one.
