# Authenticate encrypted settings in CryptoManager

`CryptoManager` uses `Cipher` to encrypt JSON settings, including passwords, with AES-CBC and stores the IV with the ciphertext. RVSec reported that it could not observe a generator for the key passed to the cipher; the code can retrieve an existing key from Android Keystore. The settings ciphertext has no authentication check, so encryption alone does not assure its integrity.

I didn't open a pull request because I could not establish the origin of the existing key, and adding authentication would require a settings format and key migration that preserves existing data.

Would you consider moving settings to authenticated encryption while retaining a reader for existing settings? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to work on a migration that keeps existing settings readable.
