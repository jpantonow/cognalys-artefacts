# Authenticate the encrypted settings in CryptoManager

RVSec reported that it did not observe a generator for the key passed to `Cipher.init` in `CryptoManager.encrypt`. The code creates a key when the keystore entry is missing and otherwise retrieves the existing key; separately, it encrypts the settings JSON with AES-CBC without authenticating the stored ciphertext, even though those settings include the database password and login password.

I didn't open a pull request because replacing the existing key would leave saved settings unreadable, and changing the settings format needs a reader for existing data and a new key authorized for the new mode.

Would you accept migrating settings to an authenticated encryption format while keeping existing settings readable? If the current behavior is intentional, please feel free to close this issue. Otherwise I'm happy to work on a migration.
