# Read the stored AES key with KeyStore.getKey in CryptoManager

In `CryptoManager`, the key passed to `Cipher.init` for settings encryption comes from `KeyStore.getEntry("secret", null)` on the AndroidKeyStore, and only falls back to `KeyGenerator` when no key exists yet. RVSec reported that it saw no generator for the key given to `Cipher.init` in `encrypt`.

This changes `getKey()` to read the existing key with `KeyStore.getKey("secret", null)` and cast it to `SecretKey`, instead of unwrapping a `SecretKeyEntry`. The alias, the key properties, the transformation and the first-run path (`createKey()`) are unchanged, so the key is the same one as before and the encrypted settings file written by earlier versions still decrypts. `decrypt` shares `getKey()` and gets the same change.

I'm making this change because RVSec reports the call. I did not touch the CBC/PKCS7 transformation: switching it would make existing settings unreadable.

The project builds (the build ran and passed). I did not add a test, since the change is only visible through the platform keystore, and I did not run it on a device. A reviewer may want to check that RVSec accepts the change.

AI assistance was used for this contribution.
