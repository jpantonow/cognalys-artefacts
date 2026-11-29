# HTTPS certificates and hostnames are not verified by default

`cachingHttpClient` in `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` has the parameter `trustAllCerts: Boolean = true`. No caller overrides it. This means every OkHttp client the app builds goes through `setupSsl` with trust-all enabled. That covers the shared client from `OkHttpClientModule.provideOkHttpClient`, which is used for feed fetching, and the client in `ProviderAPI`, which is used for the Fever, FreshRSS and Google Reader sync APIs.

With `trustAllCerts = true`, `setupSsl` does two things:

- It installs an `X509TrustManager` whose `checkServerTrusted` does nothing, so any certificate is accepted, including expired, self-signed or forged ones.
- It calls `hostnameVerifier { _, _ -> true }`, so the certificate does not even have to match the host.

Anyone who can intercept traffic can therefore impersonate any HTTPS server the app talks to. This includes someone on the same public Wi-Fi network. For the sync providers this exposes the server password, the HTTP basic-auth credentials and the session token. It also lets an attacker alter feed content or article data. HTTPS gives no protection in this configuration. The client certificate (mTLS) option does not help, because it only affects what the client presents, not how the server is checked.

I did not send a patch, because the obvious fix changes behaviour for some users. The trust-all setting is probably there so people with self-hosted servers using self-signed certificates can connect. If the default becomes `false`, the platform trust manager is used (the `else` branch already exists), and those users would have to install their CA on the device or be given another way to opt in. I think that is a decision for the maintainers.

Some options:

1. Default `trustAllCerts` to `false` everywhere and drop the trust-all path. Self-hosted users would need to install their CA certificate on the device.
2. Keep trust-all, but only as an explicit per-account opt-in. It would be off by default, with a warning in the account settings. The flag would be stored with the account's security key, like `clientCertificateAlias`, and passed into `ProviderAPI`.
3. Let the user pin a specific server certificate or fingerprint instead of trusting everything.

Whichever option is chosen, the hostname verifier should only be relaxed together with the trust setting. The shared client used for ordinary feed and image fetching should not need the override at all.

A smaller point: when no client certificate is configured, `setupSsl` calls `sslContext.init(arrayOf(clientKeyManager), ...)` with an array holding a `null` element. Passing `null` for the key managers would be cleaner.

I'm happy to prepare a pull request for whichever option you prefer.

This report was prepared with AI assistance.
