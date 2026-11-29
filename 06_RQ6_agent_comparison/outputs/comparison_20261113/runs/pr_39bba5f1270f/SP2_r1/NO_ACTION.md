Reason: violation without security impact (provider-generated IV)

RVSec flagged the `GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv)` call in `SecretEncryption.decrypt` (`commons/src/androidMain/.../SecretEncryption.android.kt:177`) because it could not trace where `iv` was randomized. I read the class in full and followed the value.

- `encrypt` (lines 152-167) calls `cipher.init(Cipher.ENCRYPT_MODE, getKey())` with no IV, reads `cipher.iv`, and stores it as the first 12 bytes of the output (`iv + encrypted`). The AndroidKeyStore provider therefore generates the IV, and it is random at its origin.
- The key is an AndroidKeyStore AES key built with `KeyGenParameterSpec` (lines 113-145). Neither builder calls `setRandomizedEncryptionRequired(false)`. The default is randomized encryption, so the keystore refuses a caller-chosen IV on encryption. A search for `setRandomizedEncryptionRequired` across the repository found no matches.
- `decrypt` only slices those 12 stored bytes (`copyOfRange(0, GCM_IV_LENGTH)`) and wraps them in `GCMParameterSpec`. The tag length is 128 bits, which is in the accepted set. The comment at lines 171-173 notes that the AndroidKeyStore cipher accepts only `GCMParameterSpec` for decryption.
- Every caller of `decrypt` that I found (`EncryptedDataStore`, `EncryptedMlsGroupStateStore`, `EncryptedKeyPackageBundleStore`, `EncryptedMarmotMessageStore`, `EncryptedPublishObligationStore`, `KeyStoreCordnBlobCipher`) passes bytes that `encrypt` produced. Search scope: `commons/src/jvmAndroid`, `commons/src/androidMain` and `amethyst/src/main`. I did not search the other modules.

The only way to change what RVSec sees at this call would be to make the code choose the IV itself. That would conflict with the keystore's randomized-encryption requirement and break every encryption. It would also replace a secure, provider-generated IV with a weaker one. Decryption has to rebuild the spec from the stored IV, so no change to this call can both satisfy the checker and keep the current behaviour. The message is a limit of what RVSec can trace, and there is no weakness to fix here. No change is proposed.

The build was not run, since no source was edited.
