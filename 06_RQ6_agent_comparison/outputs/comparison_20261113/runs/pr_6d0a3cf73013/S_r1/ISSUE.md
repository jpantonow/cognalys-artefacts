# HTTPS certificates and hostnames are not verified for any network request

While running the app through a runtime checker for TLS/crypto API usage, it flagged the SSL setup in `OkHttpClientModule.kt` (`OkHttpClient.Builder.setupSsl`). I looked at the code and I think the report is correct. It isn't a false positive.

`cachingHttpClient()` has a parameter `trustAllCerts: Boolean = true`. Nothing in the repository passes a value for it, so the default always applies. This covers the shared client from `provideOkHttpClient` and the clients created in `ProviderAPI`, which the Fever, Google Reader and FreshRSS accounts use. With the default, `setupSsl` does two things:

- It installs an `X509TrustManager` whose `checkServerTrusted` does nothing and whose `getAcceptedIssuers` returns an empty array. It then passes that manager to `SSLContext.init` and `sslSocketFactory`.
- It sets `hostnameVerifier { _, _ -> true }`.

In practice every HTTPS connection the app makes accepts any certificate for any host. That includes expired, self-signed and wrong-host certificates. A network attacker could therefore read or alter feed traffic. They could also capture the credentials sent to self-hosted sync servers: the username and password, and the HTTP basic-auth details. This applies to users who set up a client certificate too. The `trustAllCerts = true` default also takes effect in the client-certificate (mTLS) path.

I did not send a patch because the right fix depends on a product decision. Changing the default to `false` would use the platform trust store and normal hostname checks. That is the safe behaviour, but it would stop working for people who run self-hosted servers with self-signed certificates and who may rely on the current behaviour.

Possible directions:

1. Default to `trustAllCerts = false`. Add an explicit opt-in per account (for example an "Allow untrusted certificates" switch next to the client certificate option) that is off by default and shows a warning.
2. Support pinning or trusting a user-chosen certificate for a given account, instead of trusting everything.
3. Keep today's behaviour but document it, if that is deliberate.

Two smaller points in the same function:

- `sslContext.init(arrayOf(clientKeyManager), ...)` puts a possibly `null` key manager into the array when no client certificate alias is set. This only runs when trust-all is on, so it works today. If trust-all becomes opt-in, it should pass `null` for the key managers instead.
- `NoSuchAlgorithmException` and `KeyManagementException` are silently ignored. If SSL setup fails, the client carries on without the configured TLS settings and nobody is told.

I'm happy to prepare a PR for option 1 if the maintainers tell me which way they want to go.
