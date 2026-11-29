# Create a new KeyGenerator for each key-spec tier

In `KeystoreSecretVault.getOrCreateKey`, one AES `KeyGenerator` from the Android Keystore provider was created up front and then reused across the spec tiers. Each attempt called `init(spec)` and then `generateKey()`. When a tier was rejected, for example StrongBox missing on a device, the same generator was initialised again with the next spec. RVSec reported that call sequence on the generator.

This change moves `KeyGenerator.getInstance` inside the tier loop, so every attempt gets its own generator that is initialised once and generates once. The spec, tier order, logging and the final `KeystoreUnavailableException` are unchanged, and so is the key that gets created. `getInstance` stays outside the `try`, so a missing provider still throws as before.

RVSec also reported that `seal` initialises its `Cipher` with a key whose generator was not observed. That key comes from `getOrCreateKey`, so this change targets the generator's call order. I can't tell whether it clears the `seal` report, and keys loaded from the Keystore on later runs may still be reported.

The project builds (`build_check` passed). I haven't run it on a device. No test was added, because Keystore calls can't run in this module's unit tests.
