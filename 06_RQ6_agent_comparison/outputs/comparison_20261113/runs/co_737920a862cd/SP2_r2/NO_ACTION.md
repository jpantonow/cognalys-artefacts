Reason: violation without security impact: documented correct use, and every change that satisfies the check would either change what the app presents or only hide the call from the checker.

What RVSec reported: in `tlsContext` (`shared/core/src/androidMain/kotlin/dev/hermeskotlin/core/gateway/ClientCerts.android.kt:146-147`), the `KeyManager[]` given to `SSLContext.init` was not seen coming from a `KeyManagerFactory`. This matches the code (confirmed). The array is `arrayOf(keyManager)`, and `keyManager` is the app's own `MtlsKeyManager` (an `X509ExtendedKeyManager`, same file, line 71), built in `mtlsEngine` at line 112. The trust manager comes from `TrustManagerFactory` with the platform default (line 155-158), so trust and hostname validation are unchanged by this report.

Why it is the documented way to use the system store:
- The Android `KeyChain` documentation describes the flow as a callback from an `X509KeyManager` that a private key is requested, followed by `KeyChain.getPrivateKey` / `getCertificateChain` for the chosen alias (https://developer.android.com/reference/android/security/KeyChain). `MtlsKeyManager` does exactly this (lines 118-125). Key material stays in the system store and is only handed to the TLS stack (KDoc, lines 66-70).
- The choice is per host: `chooseClientAlias` (lines 78-85) resolves the alias from the SNI host captured by `SniCapturingSocketFactory`, and from the live saved gateways, with no certificate when nothing matches. Lookups are deliberately not cached (comment at lines 115-117), so a renewed certificate or a revoked grant counts from the next handshake. `MtlsKeyManagerTest` covers these cases.

Why no change is proposed:
- A `KeyManagerFactory` takes its keys from a `KeyStore` loaded up front. KeyChain keys are system-held and opaque to the app, and I did not find a platform `KeyStore` that can hold them (inferred from the API shapes; not tried on a device). The only way I see is a `KeyStore` SPI or a factory written around the same `MtlsKeyManager`. That is the same object and the same behaviour behind a different construction path, so it would only hide the call from the checker.
- Replacing the per-host lookup with a factory-built manager, which chooses by key type and issuer, would drop the host matching. The app could then present a gateway's client certificate to other hosts, and it would lose the live lookup. That changes what the app presents, and the code is already the documented use.
- Creating a `KeyManagerFactory` and discarding it, or wrapping its result in `MtlsKeyManager`, changes nothing the app uses.

Security impact: none established. The custom manager only supplies the client's own certificate. It does not touch server trust, certificate validation or hostname verification, and it presents no certificate when no alias matches the handshake's host.

Other requirements of the same rule, not reported at this call and not part of this unit: the protocol string is `"TLS"` and the `SecureRandom` argument is `null`. `"TLS"` is a negotiating context on Android and pinning it to one version would turn TLS 1.3 off, so I did not change it. These are noted here and not acted on.

Open points: no device run, and no check of whether RVSec would accept any alternative. Search covered the reported file, its common and JVM counterparts, all callers of `mtlsEngine` and `MtlsKeyManager`, the tests under `androidHostTest`, and the README, ROADMAP and CONTRIBUTING. The repository is unchanged (no edits made, no build run).
