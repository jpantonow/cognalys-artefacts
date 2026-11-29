# No maintainer action

The vault first loads an existing AES key from Android Keystore. If none exists, it initializes a Keystore key generator with AES-GCM parameters and generates the key. It retries with less restrictive device options if an attempt fails. A key loaded from the Keystore may have been generated in an earlier app session, so its generation need not be visible in the current run.

Encryption uses that key with AES-GCM and a fresh provider-generated IV. The reported observations alone do not establish a defect requiring a change or report.
