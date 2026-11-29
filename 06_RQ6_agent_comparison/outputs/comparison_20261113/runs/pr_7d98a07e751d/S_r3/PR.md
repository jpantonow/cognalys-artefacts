# Use a fresh key generator for each key-spec fallback attempt

When the vault creates its AES key, it tries up to three key specs, strictest first (StrongBox plus unlocked-device-required, then without StrongBox, then minimal). Until now it created one `KeyGenerator` before the loop and called `init` on it again for every attempt.

On a device where the first attempt is rejected, which is any device without StrongBox, that one generator was used after it had already thrown. Android doesn't promise that a generator is usable after a failed `init` or `generateKey`, and a runtime check of the Java crypto API calls flagged the repeated `init` as an unexpected call sequence.

This change moves `KeyGenerator.getInstance` inside the loop, so each attempt starts with a new generator. The key specs, their order, the fallback behaviour, the logging and the error thrown when every attempt fails are all unchanged. Nothing is stored differently, and existing keys and sealed data are unaffected.

I'm not proposing a change to `seal`. The same check also reported that the key passed to `Cipher.init` in `seal` had no observed generator. I believe that's a false positive: when the key already exists, it's loaded from the Android Keystore rather than generated in that process. The cipher also leaves IV generation to the Keystore, which is what you want for AES-GCM, so I left it alone.

I haven't run this on a device with a failing first tier. I only confirmed that the reasoning above fits the code. `assembleDebug` builds and passes. I didn't run the unit tests, and I didn't add a new one, since the behaviour needs a real Keystore.

AI use: this contribution is AI-assisted.
