# Use a fresh key generator for each vault fallback tier

KeystoreSecretVault.getOrCreateKey reuses one javax.crypto.KeyGenerator across fallback tiers when creating the AES key that encrypts saved secrets and the database passphrase. RVSec reported an unexpected call sequence. I create a fresh generator per tier so retries don't initialise the same object twice.

Android [documents reusable generators](https://developer.android.com/reference/javax/crypto/KeyGenerator). I made this change for RVSec's sequence check; I haven't established a security impact. Existing keys, fallback settings and the stored format remain unchanged.

The supplied build check passes with ANDROID_USER_HOME pointing to a writable temporary directory for debug signing. I added no unit test because this concerns Android Keystore provider calls. Device fallback, older-data reads and RVSec acceptance for generated and loaded keys still need verification. Tests were not run.
