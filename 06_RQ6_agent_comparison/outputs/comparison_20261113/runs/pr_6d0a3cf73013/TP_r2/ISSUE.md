# Certificate checks are disabled in setupSsl

I found that `setupSsl` passes a trust manager with an empty server certificate check to `SSLContext.init`; RVSec reported that the manager was not obtained from a trust manager factory. The default clients also accept every hostname, so they do not verify the identity of HTTPS servers. I expect connections to verify the server certificate and hostname.

I didn't open a pull request because the code explicitly enables this behavior by default, and replacing it could prevent existing feeds or accounts from connecting to their servers.

Is accepting unverified certificates and hostnames intentional for these connections? The issue can simply be closed if the current behavior is intentional.

Otherwise I'm happy to help develop a change that verifies servers while providing a suitable way to support private certificates.
