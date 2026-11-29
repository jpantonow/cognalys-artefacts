# No action

The TLS context uses a custom key manager to choose the client certificate associated with a gateway host. It retrieves the selected private key and certificate chain from Android KeyChain; when no alias is selected, it supplies no client certificate. A key manager need not come from a factory for this use.

Server certificates are checked using the platform's default trust manager. The reported origin of the client key manager does not by itself indicate a security defect or require a change.
