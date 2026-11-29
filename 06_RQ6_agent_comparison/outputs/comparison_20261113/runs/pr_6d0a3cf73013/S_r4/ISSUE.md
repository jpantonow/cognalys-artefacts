# HTTPS certificates and host names are not verified for any network request

While reviewing how the app sets up TLS, I found that every HTTPS connection the app makes skips certificate validation and host name checking. This was found with an automated runtime checker and then confirmed by reading the code. I have not changed any code, because the fix involves a decision about behaviour for self-hosted users that I think belongs to the maintainers.

## What happens

In `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt`, `cachingHttpClient` has the parameter `trustAllCerts: Boolean = true`. Neither caller overrides it:

- `OkHttpClientModule.provideOkHttpClient` (the shared client used for local feeds and general fetching) calls it with the default.
- `ProviderAPI` (the base of the Fever and Google Reader / FreshRSS clients) calls it with only `clientCertificateAlias`.

Because the default is `true`, `setupSsl` always runs. It installs a hand-written `X509TrustManager` whose `checkServerTrusted` does nothing and whose `getAcceptedIssuers` returns an empty array. It also sets a host name verifier that always returns `true`.

The result is that any certificate is accepted for any host: expired, self-signed, issued for another domain, or forged. A person on the same network (public Wi-Fi, a hostile access point) can intercept or alter traffic. That includes feed content and, for Fever, Google Reader and FreshRSS accounts, the username and password sent to the sync server, and the API tokens returned.

The `trustAllCerts` option dates from the commit that added client certificate (mTLS) support, so it looks like it was meant for users with self-signed servers, but it is currently on for everyone and there is no setting to turn it off.

## Why I did not send a patch

Simply changing the default to `false` would close the hole. In that case the platform trust store would be used (OkHttp's defaults, or `platformTrustManager()` when a client certificate is set). But it would also stop working for anyone who currently syncs with a self-signed or private-CA server and relies on the present behaviour. Doing it properly probably needs one of these, and I would like to know which you prefer:

1. Default to normal certificate validation, and add an opt-in per-account setting such as "Allow untrusted certificates", clearly labelled as unsafe.
2. Default to normal validation and let users trust their own CA through the Android user certificate store (no code needed for that, but it needs documenting).
3. Offer certificate pinning or "trust this certificate on first use" for self-hosted servers.

In any of these, the always-true host name verifier should go away unless the user has explicitly opted in. The trust-all manager should only be created in that opt-in path.

## Suggested next step

Let me know which option you want, and I'm happy to send a pull request for it.
