# Use a fresh KeyGenerator for each key-spec tier

In `KeystoreSecretVault.getOrCreateKey` I noticed that a single `KeyGenerator` (AES, AndroidKeyStore) is created once and then `init`-ed again with each fallback `KeyGenParameterSpec` tier. When an earlier tier is rejected (for example StrongBox on a device without it), the same generator gets a second or third `init` before `generateKey`. RVSec reported that call sequence on this generator.

This change moves `KeyGenerator.getInstance` inside the tier loop, so every attempt is its own `getInstance`, `init`, `generateKey` sequence on a new generator. The specs, the tier order, the logging and the failure path (`KeystoreUnavailableException` after the last tier) are unchanged. The key alias, algorithm and wire format are untouched, so existing sealed data still reads.

Notes for review:
- RVSec also flagged `seal` because no generator of the key passed to `Cipher.init` was observed. I haven't confirmed whether this change affects that report. A key loaded from the Keystore on later runs, rather than generated in-process, is not touched.
- No unit test added: the code only runs against the AndroidKeyStore provider.
- `./gradlew` debug build via the build check passed. I haven't run it on a device or run the tests.
