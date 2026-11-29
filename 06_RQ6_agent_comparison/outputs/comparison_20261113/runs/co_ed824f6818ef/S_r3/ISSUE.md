# Passphrase-protected SSH private keys use a weak home-grown key derivation

While running the app under a runtime crypto-usage checker, the AES key and IV used to protect generated SSH private keys were flagged as not coming from a recognised source of key material. I looked at the code and I think the warning points at a real, if modest, weakness. I have not changed anything because a fix affects the stored key format and needs a decision from you.

**Where**

The passphrase-encryption helper in `app/src/main/kotlin/io/treehouses/remote/ssh/` (the `encrypt` and `decrypt` functions), called from `PubKeyUtils.getEncodedPrivate` / `decodePrivate`. These are used when a user generates an SSH key with a passphrase (`BaseSSHKeyGen`, `KeyUtils`) and when such a key is loaded (`SSH.kt`).

**What it does today**

- The passphrase plus an 8-byte random salt is hashed with SHA-256, repeated 1000 times.
- The first 16 bytes of the result become the AES-128 key and the next 16 bytes become the CBC IV. Both are built directly from the SHA-256 output.
- There is no integrity check on the ciphertext. A wrong passphrase is only noticed if the padding or the key encoding happens to fail to parse.

**Why it matters**

- 1000 rounds of plain SHA-256 is a very cheap guess rate for an offline attacker who gets hold of the stored key blob (for example from a device backup). A password-based KDF such as PBKDF2-HMAC-SHA256 with a much higher iteration count, or a memory-hard KDF, would be a better fit. Android provides PBKDF2 through `SecretKeyFactory`.
- The IV is derived from the passphrase and salt rather than generated randomly and stored. The salt is random per key, so the IV does not repeat in practice, but it is not the usual construction.
- The code is copied from a 2008 helper (and, via ConnectBot, its key storage format), so this is inherited design rather than a recent regression.

**Why I did not send a patch**

Switching the KDF changes the derived key, so every key already saved with the old scheme would stop decrypting. A safe change needs a format version marker (or a try-new-then-fall-back-to-old read path), with re-encryption of existing keys on the next successful unlock. How to do that, and whether the migration is worth it for this app, is your call.

**Suggested direction**

1. Add a version byte to the stored blob.
2. For new keys, derive the key with PBKDF2-HMAC-SHA256 (or similar) with a high iteration count, use a random IV stored alongside the salt, and preferably switch to an authenticated mode such as AES-GCM.
3. Keep the current scheme for reading old blobs, and re-encrypt them in the new format once unlocked.

I am happy to prepare a patch along these lines if you would like one and agree on the migration approach.

This report was prepared with AI assistance.
