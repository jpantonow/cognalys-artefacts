# Settings ciphertext lacks authentication in CryptoManager

I found that `CryptoManager` uses `Cipher` to encrypt the settings JSON with AES-CBC, including values used for login and database access. The saved ciphertext has no authentication tag or separate MAC, so the app has no cryptographic check that the stored settings have remained unchanged.

RVSec reported that it did not observe a generator for the key passed to `Cipher.init`; the code generates a key on first use and otherwise retrieves the existing keystore entry. I didn't open a pull request because changing the encryption format would also need a way to read settings written by earlier versions.

Would you like the settings file to use authenticated encryption while retaining a reader for existing data? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to work on a migration that preserves existing settings.
