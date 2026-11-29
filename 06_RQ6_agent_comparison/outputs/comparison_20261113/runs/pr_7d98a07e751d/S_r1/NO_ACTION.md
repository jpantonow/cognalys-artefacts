# No action

I looked at both runtime-checker reports against the secret vault (`KeystoreSecretVault.kt`) and concluded that neither points to a defect worth sending to the maintainers. I changed no source files.

**Report about `seal` ("no generator of the key given to `Cipher.init` was observed").** This is a false positive. In the normal case `seal` gets its key from the Android Keystore by alias, because the key was created on an earlier run, and the checker only sees keys created through a key generator in the same process. The cipher usage is correct for the Keystore. It is AES-256-GCM, and the caller does not supply an IV, so the Keystore generates a fresh random one for each encryption. That is the mode the Keystore requires, since it rejects caller-chosen IVs when a key is used for encryption. `seal` also checks the IV length and writes it into the sealed blob. Nothing here needs fixing.

**Report about `getOrCreateKey` (unexpected call sequence).** The method creates one key generator and calls `init` and `generateKey` on it once per fallback tier. If a tier fails, the same generator is re-initialised with the next, looser spec. The checker flags this because the sequence is not the plain "create, init, generate" order. I found no functional problem in it. Re-initialising a Keystore key generator resets its spec, and a failed attempt leaves no alias behind. The code's comments say a Samsung A42 falls back to the minimal tier and works.

I considered creating a fresh generator for each tier so the sequence is always the plain one. That would change no behaviour and fix no bug, and it would only quiet the checker. `CONTRIBUTING.md` says the maintainers want security reports and bug reports for shipped features, and that other unsolicited PRs are closed. The project also treats this vault as sensitive code that should change rarely. A behaviour-neutral edit to it, made to satisfy a tool, is not something they asked for. Opening an issue would also add noise, because nothing is broken.

I did not run the build, because I made no code change.
