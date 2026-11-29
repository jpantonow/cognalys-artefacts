# Create a new KeyGenerator for each key-spec tier

When the vault creates its AES key, it makes one `KeyGenerator` for the Android Keystore and then calls `init(spec)` on it once per fallback tier. If a tier's `init` throws (for example StrongBox is unavailable), the same generator is initialised again with the next spec before `generateKey()`. RVSec, a runtime checker for Java crypto API use, reported that call sequence on `KeyGenerator`.

This change moves `KeyGenerator.getInstance` inside the tier loop, so each tier gets its own generator that goes through `getInstance`, `init`, `generateKey`. The spec for each tier, the tier order and the error handling are unchanged. A failure in `getInstance` still propagates as before, outside the `try`.

RVSec also reported that the key passed to `Cipher.init` in `seal` had no observed generator. On a fresh install that key comes from this method, so I expect this change to resolve it. When the key is loaded with `KeyStore.getKey` instead, no generator runs in that process, and I haven't changed that path.

The project builds (`assembleDebug` passed). I didn't run the tests, a device, or RVSec again, so please check whether RVSec now accepts it.
