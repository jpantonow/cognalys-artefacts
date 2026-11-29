# HTTP client accepts every TLS certificate and hostname by default, including for account sync

While running the app under a runtime checker for TLS and cryptography API use, I found that the HTTP client trusts any certificate. The checker flagged the trust manager passed to the TLS context in `setupSsl` (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt`). That trust manager is a class defined in the app, not one obtained from the platform's trust manager factory.

## What the code does

`cachingHttpClient` has a parameter `trustAllCerts: Boolean = true`. No caller overrides it, so it is always on. This covers:

- the shared client from `provideOkHttpClient`
- the clients built in `ProviderAPI` for the Google Reader, FreshRSS and Fever accounts

When the flag is on, `setupSsl` does two things:

- It installs a hostname verifier that returns `true` for every host.
- It installs an `X509TrustManager` whose `checkServerTrusted` and `checkClientTrusted` do nothing.

Certificate chain validation and hostname checks are therefore both disabled for every HTTPS connection the app makes.

## Why it matters

Anyone on the network path, such as a hostile Wi-Fi network or a malicious proxy, can present any certificate and the app will accept it. For the sync accounts this exposes the server URL, the username and password, and the HTTP basic-auth credentials. An attacker could also tamper with the feed content the app shows.

As far as I can tell, this also applies when a client certificate (mTLS) is configured. The client certificate is presented, but the server's certificate is still not checked.

## Why I did not send a patch

The obvious fix is to default `trustAllCerts` to `false`, so the platform trust manager is used. That is already what the `else` branch does. It would stop self-hosted servers with self-signed certificates from connecting. There is currently no setting for those users, so this is a product decision for the maintainers. I did not want to break their sync without agreement.

## Suggested direction

- Default to the platform trust manager and platform hostname verification.
- If self-signed servers need to keep working, make the bypass an explicit per-account option. It should be off by default and carry a clear warning. A better alternative is to let the user pin or import the server's certificate.
- Keep the key manager (client certificate) setup separate from the trust decision, so that adding a client certificate does not turn off server validation.

Separately, `sslContext.init(arrayOf(clientKeyManager), ...)` passes an array holding `null` when no client certificate is set. It would be cleaner to pass `null` or an empty array in that case.

I haven't changed any code and haven't built the project for this report. I'm happy to send a patch once you've decided which behavior you want.

This report was prepared with AI assistance.
