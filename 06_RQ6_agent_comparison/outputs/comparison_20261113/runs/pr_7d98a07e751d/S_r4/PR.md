# Create a fresh key generator for each Keystore spec tier

When the vault key is first created, the code tries up to three key specs, from strictest to most relaxed. Until now it created one `KeyGenerator` and called `init()` on it once per tier. After a rejected spec, the next tier re-initialised the same object.

This PR creates a new `KeyGenerator` inside each attempt. The sequence per attempt is now get instance, `init(spec)`, `generateKey()`. A generator whose `init()` just threw is never reused.

Nothing else changes. The tiers, the key spec, the alias, the logging, the final `KeystoreUnavailableException` and the sealed-blob format are all the same. The change is a few lines in `KeystoreSecretVault.getOrCreateKey`.

I'm not aware of a failure this fixes. Re-initialising a generator is permitted, and the Android Keystore provider resets itself after a failed `init`. The motivation is robustness. This code path runs on devices with vendor-specific Keystore quirks (see the A42 note in the comment above it), and it is cheap to stop depending on how each vendor's provider behaves after a failed `init`. I found it because a runtime checker for crypto API usage flagged the repeated `init` calls on one generator.

The same checker also flagged `seal`, saying it never saw the key being generated. I did not change anything for that, because it looks like a false positive. `getOrCreateKey` first loads the existing key from the Keystore, so on any run after the first the key was generated in an earlier process, where the checker cannot see it.

I have not tested this on a device. That includes the fallback path, which needs a device that rejects the strict spec. The change does not touch the successful path, which still ends in `generateKey()` after one `init(spec)`.

The project builds: `assembleDebug` passed. I did not run the unit test suites.

AI use: this contribution is AI-assisted.
