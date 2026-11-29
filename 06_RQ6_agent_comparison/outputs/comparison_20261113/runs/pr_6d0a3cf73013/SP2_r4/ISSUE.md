# Trust-all certificates in OkHttpClientModule.setupSsl

RVSec flagged the `SSLContext.init` call in `setupSsl`: its trust manager is an app-defined class whose checks do nothing, and `hostnameVerifier { _, _ -> true }` sits beside it. `cachingHttpClient` defaults `trustAllCerts = true` and no caller passes false, so every HTTPS connection, including the Fever, Google Reader and FreshRSS logins, accepts any certificate and host name. Android's TLS guide advises against a do-nothing `TrustManager`.

I didn't open a pull request because using the system trust manager (the existing `else` branch) would stop self-hosted servers with self-signed or private-CA certificates from connecting, and no setting would keep them working. The `@SuppressLint` suggests this is deliberate.

Is trusting every certificate intended for all users, or would you accept an opt-in setting or certificate pinning, with system trust as the default? If it is intentional, this issue can simply be closed.

Otherwise I'm happy to send a pull request for the option you prefer.
