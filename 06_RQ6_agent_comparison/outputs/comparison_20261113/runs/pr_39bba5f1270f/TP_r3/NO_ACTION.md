Reason: violation without security impact

For data encrypted by the current Android implementation, `SecretEncryption.encrypt` lets the cipher generate the IV and stores it before the ciphertext; `decrypt` reads that same IV back ([source](commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt)). Android documents that randomized encryption is required by default for newly generated keystore keys and that caller-supplied IVs are rejected for GCM encryption ([Android documentation](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec.Builder#setRandomizedEncryptionRequired(boolean))).

The report does not establish an IV problem in this storage path. The provenance of every older or externally supplied record was not established, and replacing the stored IV would prevent those ciphertexts from being decrypted. No source change is proposed.
