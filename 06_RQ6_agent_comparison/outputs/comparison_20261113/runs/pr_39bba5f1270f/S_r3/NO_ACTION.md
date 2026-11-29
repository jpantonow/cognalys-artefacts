# No action: the report is a false positive

The runtime checker flagged `SecretEncryption.decrypt` because the IV passed to `GCMParameterSpec` was "not observed to come from a randomized source". I read the Android implementation (`SecretEncryption.android.kt`) and the desktop one (`SecretEncryption.jvm.kt`). I don't think this needs a code change.

`decrypt` is the inverse of `encrypt`. It has to use the IV that `encrypt` produced, so it reads the first 12 bytes of the stored blob and passes them to `GCMParameterSpec`. The IV is therefore never random at that point, and it should not be. Generating a new IV on decrypt would make every decryption fail the authentication check. The checker can only see that the bytes came from an array and not from a random generator, because the randomness was applied at encryption time, in an earlier call and possibly an earlier process.

The encrypt side is correct:

- On Android, `encrypt` calls `cipher.init(Cipher.ENCRYPT_MODE, key)` with no caller-supplied parameters. The AndroidKeyStore provider then generates a fresh random 12-byte IV for each operation. By default it rejects a caller-chosen IV for encryption, so a reused or predictable IV can't be introduced by accident. The code prefixes `cipher.iv` to the ciphertext.
- On desktop, `encrypt` also calls `init` without parameters. The JDK's AES/GCM implementation draws a fresh random IV from a `SecureRandom` on each call. The key is 32 bytes from `SecureRandom`.
- Both sides use the 12-byte IV length and a 128-bit tag, which are the recommended GCM values.

A change that only silenced the warning would add risk and no security benefit. Supplying our own IV on encrypt would replace the provider's guaranteed-random IV with code we would have to keep correct. Changing decrypt is not possible without breaking existing stored data.

I did not change any files, so I did not run the build.
