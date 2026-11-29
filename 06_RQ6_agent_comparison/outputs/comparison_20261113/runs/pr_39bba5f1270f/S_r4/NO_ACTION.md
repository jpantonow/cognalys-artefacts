# No action: the IV warning on the decrypt path is a false positive

The checker reported that the IV passed to `GCMParameterSpec` in `SecretEncryption.decrypt` was not seen coming from a randomized source.

I read both implementations: the Android one (`SecretEncryption.android.kt`) and the desktop one (`SecretEncryption.jvm.kt`). In both, `decrypt` has to take the IV from the stored data. It copies the first 12 bytes of the input, which are the prefix `encrypt` wrote, and passes them to `GCMParameterSpec`. A decrypting cipher must be given the exact IV used at encryption time. A fresh random value there would make every decryption fail, so the decrypt side can't be changed.

The IV is generated on the encrypt side. `encrypt` calls `cipher.init(Cipher.ENCRYPT_MODE, key)` without supplying an IV. The provider then generates a random one, and the code reads it back with `cipher.iv` and prepends it to the ciphertext. On Android the AndroidKeyStore key is built with its default setting that requires randomized encryption. That setting refuses caller-supplied IVs when encrypting. On desktop the JDK's AES/GCM provider also generates a random 12-byte IV when none is given. So no IV is ever reused or chosen by the app.

The checker most likely can't link the IV bytes it sees on decrypt to the random IV generated in an earlier encrypt call. They may even have been written by a previous process run. That is a limit of the runtime check, not a defect in the code.

Nothing needs to change, so I'm not sending a PR or an issue. I changed no source files and did not run the build.
