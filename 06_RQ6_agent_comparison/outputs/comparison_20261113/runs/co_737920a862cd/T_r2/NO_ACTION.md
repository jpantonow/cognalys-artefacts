# No action needed

The custom key manager selects the client certificate chosen for the gateway and obtains its private key and certificate chain from Android KeyChain. It is passed directly to the TLS context because certificate selection depends on the gateway host.

Server certificates are verified separately using the platform's default trust manager. The key manager's origin alone does not indicate a TLS security problem, so no change or maintainer report is warranted.
