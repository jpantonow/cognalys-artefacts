# No action: runtime checker warning on getAndroidSecretKey

A runtime checker for Java crypto API usage flagged `SecretService.getAndroidSecretKey` because the sequence of KeyStore calls it observed did not match the checker's expected pattern. I looked at the code and don't think the maintainers need to hear about it.

What the code does:

- `SecretService` keeps one `KeyStore` instance, created once with `KeyStore.getInstance("AndroidKeyStore")` (line 54).
- `getAndroidSecretKey` calls `load(null)` on that instance and then `getEntry(alias, null)`.
- If there is no secret key entry, it creates a key with `KeyGenerator` on the same provider.

Why I think this is a false positive:

- The `getInstance` call happens in the object initializer, not in the method. A checker that looks at one method at a time sees `load` without `getInstance` before it. A checker that sees repeated `load` calls on a shared instance may also complain.
- For the `AndroidKeyStore` provider, `load(null)` takes no stream or password. It only marks the instance as initialized and is safe to call repeatedly. The `null` protection parameter to `getEntry` is the normal usage for this provider, because key material never leaves the secure hardware or keystore daemon.
- I found no wrong algorithm, no weak parameters, and no missing step. The key spec is AES/GCM/NoPadding and the code handles a missing entry.

I considered moving `getInstance` and `load` into the method so the call order is visible in one place. That would only quiet the warning. It would create a new `KeyStore` object on every key lookup for no functional benefit, and the other methods in the class use the shared instance the same way. A PR that only changes code to satisfy a checker, with no behavior change, would be noise for the maintainers.

I did not change any code or run the build.
