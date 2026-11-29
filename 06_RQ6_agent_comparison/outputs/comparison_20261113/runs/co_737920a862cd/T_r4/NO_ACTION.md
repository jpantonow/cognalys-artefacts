# No action

The TLS context uses a custom key manager to select a client certificate for the gateway being contacted and obtain its key and certificate chain from Android's certificate store. A key manager does not need to come from a factory for this use.

Server certificates are checked using the system's default trust manager. The reported origin of the key manager does not by itself indicate a security problem or require a change.
