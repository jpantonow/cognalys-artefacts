# Key derivation uses a deterministic salt; consider a random per-message salt (format change)

While checking how the app uses the Java crypto APIs, I noticed something about key derivation in `app/src/main/java/com/vauth/salty/utils/HashUtils.kt`. I did not change any code, because the fix alters the stored message format and that is your decision.

The PBKDF2 salt is built as the build-time `APP_SALT` plus the text the user typed, and that same user text is also the PBKDF2 password. The salt is therefore fixed for a given passphrase and is not random. The same passphrase always gives the same AES key, on every device and for every message. The 12-byte GCM nonce is random for each message, so nonce reuse is not a concern.

In practice this makes the derived key somewhat cheaper to attack. An attacker can precompute keys for common passphrases against one known `APP_SALT`. The default `Salty@AES-256` is public in `app/build.gradle`, and it is used for every build that doesn't set the `APP_SALT` environment variable. The salt adds almost nothing beyond the passphrase itself. The 600,000 iterations help, but a random salt is the standard way to remove the precomputation advantage.

A possible change is to generate 16 random bytes per message and mix them into the PBKDF2 salt. They would be stored with the output, for example as `salt || iv || ciphertext`. Decoding would read them back from the front of the message. This has two costs:

- Messages encoded by earlier versions would no longer decode with the new format. You would need a version marker or a fallback path for the old layout.
- The encoded text gets 16 bytes longer.

Questions for the maintainers:

1. Is the deterministic derivation intentional, for example so that two people can exchange messages using only a shared passphrase? A random salt stored in the message would still allow that, because the salt travels with the ciphertext.
2. If you want the change, how should existing history entries and messages that are already encoded be handled?

I can send a patch once you say which way to go on compatibility.

This report was prepared with AI assistance.
