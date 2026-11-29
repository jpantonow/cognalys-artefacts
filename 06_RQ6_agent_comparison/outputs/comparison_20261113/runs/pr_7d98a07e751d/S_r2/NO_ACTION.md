# No action: both runtime-checker reports describe correct use of the Android Keystore

I read the vault class (`androidApp/.../storage/KeystoreSecretVault.kt`) against both reports. I didn't change any code and didn't run the build, because nothing was edited.

## "No generator of the key given to Cipher.init was observed" (in `seal`)

`seal` gets its key from `getOrCreateKey()`. After the first run, that call just loads the existing key from the `AndroidKeyStore` provider. The key was generated in an earlier process, so the checker can't have seen a generator for it. Keys held in the Keystore are meant to be used this way: the key material never leaves secure hardware, and the app only ever holds a handle to it.

The `Cipher.init(ENCRYPT_MODE, key)` call with no IV is also correct. A Keystore AES-GCM key refuses a caller-supplied IV by default, because it generates a fresh random one. The code then reads that IV back and checks that it is 12 bytes. Passing our own IV would be the less safe choice.

This looks like a limit of the checker. It can only trace keys generated within the observed run, not keys loaded from persistent storage. I don't see a code change that would be an improvement here.

## "Observed call sequence is not accepted" (in `getOrCreateKey`)

The method creates one key generator and then walks through the fallback tiers, calling `init` and `generateKey` on that same instance for each attempt. If a tier fails, the next one re-initialises the same generator. That is legal for the JCA, and the Keystore generator keeps no state between attempts that would matter here. The failed attempts are the intended fallback behaviour, documented in the method comment.

Creating a new generator for each tier would probably make the checker's sequence look cleaner. I couldn't confirm that, because I have no device or runtime checker. It would also change security-sensitive code on the strength of a tool's output alone, and `CONTRIBUTING.md` says unsolicited changes that aren't fixes for real bugs aren't wanted. So I'm not proposing it.

## Out of scope: possible race on first use

While reading the code I noticed a possible issue that neither report mentions. Several `KeystoreSecretVault` instances are created (in the service and the view model), and `getOrCreateKey` has no lock around its "load, else generate" step. If two first-time `seal` calls overlapped, both could generate a key under the same alias. I haven't reproduced this or checked how the callers are ordered. Because it is unconfirmed and was not reported, I'm not filing it. If a maintainer already knows the first seal always runs before any concurrent use, there is nothing to do.
