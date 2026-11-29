# Read the Keystore key in CryptoManager with KeyStore.getKey

In `CryptoManager.getOrCreateKey()` the app looks up its AES key in the AndroidKeyStore with `KeyStore.getEntry(alias, null)`, casts the result to `KeyStore.SecretKeyEntry` and calls `secretKey` on it. If nothing is stored under the alias, it creates a new key. RVSec reported this call sequence on `KeyStore`, because it expects keys to be read with `getKey`.

This change reads the key with `keyStore.getKey(KEY_ALIAS, null) as? SecretKey` and falls back to `createKey()` when it is null. This is the standard way to read a key from a `KeyStore`. For the AndroidKeyStore it returns the same key as the entry lookup did, so the stored alias, the key properties and the `encrypt`/`decrypt` data format are unchanged, and values encrypted by earlier versions still decrypt. The change is limited to `CryptoManager`, and I am not claiming a security impact.

`NsAnalyticsCryptoManager` has the same lookup, but RVSec did not report it, so I left it alone.

I ran the debug build and it passed. I did not run the tests or try it on a device, so a reviewer may want to check that existing stored credentials still decrypt. I also can't say whether RVSec will accept the change. AI assistance was used for this contribution.
