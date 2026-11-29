The vault first looks for an existing Android Keystore key and generates one only if it is absent. A key used for encryption may therefore have been created in an earlier run, outside the observed call sequence.

When creation is needed, the vault initializes the generator with an AES-GCM configuration before generating the key. If a device rejects a configuration, it retries with a less restrictive configuration while retaining AES-GCM and a 256-bit key. Encryption uses a provider-generated IV. The reported observations do not establish a cryptographic misuse or a need for a code change.
