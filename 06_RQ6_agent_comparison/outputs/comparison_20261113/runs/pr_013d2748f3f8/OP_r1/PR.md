# Retrieve stored encryption keys directly from KeyStore

CryptoManager currently encrypts serialized UserSettings JSON with javax.crypto.Cipher using a key extracted from KeyStore.SecretKeyEntry. RVSec reported that no generator was observed for the key passed to Cipher.init. I changed the existing-key path to obtain the SecretKey directly through [KeyStore.getKey()](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec#example-aes-key-for-encryptiondecryption-in-gcm-mode).

I made this change solely to address the RVSec report. I kept the AndroidKeyStore alias and key-creation fallback, preserving the key and ciphertext format used by existing settings.

The supplied build check passed assembleDebug for both flavours. I added no unit test because this retrieval depends on AndroidKeyStore; tests were not run. Device checks for first-run key creation and reading existing settings after restarting, and an RVSec rerun, remain outstanding.
