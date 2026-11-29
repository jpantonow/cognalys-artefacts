# Authenticate settings encrypted by CryptoManager

`CryptoManager` uses `Cipher` with AES-CBC to encrypt the JSON settings, which can include the app password and database password. RVSec reported that it did not observe a generator for the key passed to `Cipher.init`; the code can retrieve an existing Android Keystore key or generate a new one. Separately, the stored ciphertext has no authentication tag, so encryption alone does not verify that the settings are unchanged.

I didn't open a pull request because the reported key may already have been generated and the existing settings depend on the stored key. Adding authentication needs a format and key migration that can still read existing settings.

Would you prefer to migrate these settings to authenticated encryption while retaining a reader for the existing format? This issue can simply be closed if the current behavior is intentional. Otherwise I'm happy to work on a migration.
