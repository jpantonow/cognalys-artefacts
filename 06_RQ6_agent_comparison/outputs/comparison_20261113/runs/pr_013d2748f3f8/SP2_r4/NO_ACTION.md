Reason: violation without security impact: documented correct use

RVSec reported that the key passed to `Cipher.init` in `CryptoManager.encrypt` (common/src/main/java/com/yogeshpaliyal/common/utils/CryptoManager.kt:42) was not seen being produced by a key generator.

What the code does (confirmed, read in full):
- `getKey()` (lines 19-22) first looks up the alias `"secret"` in the `AndroidKeyStore` with `keyStore.getEntry("secret", null)`. Only when the entry is missing does it call `createKey()`.
- `createKey()` (lines 24-38) builds the key with `KeyGenerator.getInstance("AES")`, initialised with a `KeyGenParameterSpec` for that alias, and calls `generateKey()`. The key is therefore generated exactly once, on first use, and stored in the Keystore.
- On every later call, including after an app restart, `encrypt` and `decrypt` receive the key read back from the Keystore. That is the situation RVSec saw: the key came from a lookup, not from a generator call in that run.
- `UserSettingsSerializer` (UserSettingsSerializer.kt:27-36) is the only caller of `encrypt`. It encrypts the serialised `UserSettings` for the DataStore file `user-settings.json` (UserSettingsDataStore.kt:14-17). The reader is `decrypt` (CryptoManager.kt:66-92), which uses the same `getKey()`.

Why no change is proposed:
- The Android documentation describes this as the intended pattern: generate a key once through `KeyGenerator` with the `AndroidKeyStore` provider and a `KeyGenParameterSpec`, then fetch it later from the `KeyStore` (https://developer.android.com/privacy-and-security/keystore, "Use the Android Keystore provider" and "Work with keystore entries").
- The only change that would make a generator appear on every run is to generate a new key each time. That would replace the key for the alias, so the existing encrypted settings file could no longer be decrypted, and it would defeat the purpose of persisting settings. Moving the lookup or wrapping it in another helper would not change what RVSec sees.
- The key is non-exportable Keystore material and its generation parameters are set in code (AES, CBC, PKCS7, randomized encryption required). Where the key bytes come from is not in question; I found no security impact from this report.

Not examined further: the rule also restricts AES to authenticated or stream modes, while this code uses AES/CBC/PKCS7. RVSec did not report that at this call, and changing it would need a migration for the stored settings file, so I have kept it out of this unit. There are no unit tests for `CryptoManager` (only `androidTest` directories exist), and I did not run the app or the build because no source edits were made.
