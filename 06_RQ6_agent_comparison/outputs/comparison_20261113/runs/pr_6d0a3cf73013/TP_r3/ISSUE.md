# Certificate checks are bypassed in setupSsl

The HTTP clients use `SSLContext.init` with a trust manager that accepts every certificate chain, and `setupSsl` also accepts every hostname. RVSec reported the custom trust manager passed to this call. These clients can send account credentials, so connections should verify the server's certificate and hostname.

I didn't open a pull request because the bypass is explicitly selected by default and changing it could prevent existing users from connecting to their configured servers.

Is the bypass intended to support servers with certificates Android does not trust? If this behavior is intentional, please feel free to close this issue.

Otherwise I'm happy to help add a way to trust the appropriate certificates while restoring verification.
