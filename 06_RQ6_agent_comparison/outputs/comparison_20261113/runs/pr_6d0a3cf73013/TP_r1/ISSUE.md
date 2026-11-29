# Certificate checks are bypassed in setupSsl

RVSec reported that `SSLContext.init` receives an app-defined trust manager in `setupSsl`. The default client accepts server certificates without checking them and also accepts any hostname. I think HTTPS connections should verify both, especially because service requests can carry account credentials.

I didn't open a pull request because the trust-all path is enabled by default and explicitly suppresses the warning, so changing it could affect existing server connections. I couldn't find a user setting that preserves that behavior selectively.

Should connections use normal certificate and hostname verification by default, with a way to support servers that need different trust settings? This issue can simply be closed if the current behavior is intentional.

Otherwise I'm happy to help implement the approach you prefer.
