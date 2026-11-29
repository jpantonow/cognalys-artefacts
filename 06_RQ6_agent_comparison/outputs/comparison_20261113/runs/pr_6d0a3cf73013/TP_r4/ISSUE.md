# Restore server verification in setupSsl

The default HTTP clients pass an app-defined trust manager to `SSLContext.init` that accepts every server certificate, and `setupSsl` also accepts every hostname. RVSec reported the trust manager passed to that call. Server certificates and hostnames should be verified so account credentials and feed requests are sent to the intended server.

I didn't open a pull request because the trust-all path is the default and explicitly suppresses the custom trust manager warning; removing it could change connections users rely on.

Is accepting servers without trusted certificates intended for these clients? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to help add certificate verification while accounting for the server configurations you want to support.
