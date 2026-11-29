# No action: key passed to Cipher.init in CryptoManager.encrypt

The runtime checker reported that it never saw the key given to `Cipher.init` in `CryptoManager.encrypt` being generated. I read the code and don't think this is a defect, so nothing should be sent to the maintainers.

`encrypt` gets its key from `getKey()`. That method first looks up the entry named "secret" in the `AndroidKeyStore`. If no entry exists, it calls `createKey()`, which builds the key with `KeyGenerator` and a `KeyGenParameterSpec` (AES, CBC, PKCS7 padding, randomized encryption required) and returns it.

The checker only watches one run of the app. On any run after the first, the key is already in the Android Keystore and `getEntry` returns it. The generator call therefore never runs in that session, and the checker reports it as missing. The key is still hardware-backed, non-exportable, and generated with proper parameters. Keys created in an earlier session and fetched from the keystore are the intended way to use it.

I found no change to propose for this report. I did not build the project, because I made no code changes.

I also noticed that AES/CBC provides no authentication of the ciphertext. That is a separate design question that this report doesn't show, so I'm not raising it here.
