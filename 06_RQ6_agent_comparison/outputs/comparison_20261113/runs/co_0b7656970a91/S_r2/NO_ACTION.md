# No action needed

The checker flagged the app for creating a SHA-1 digest in `app/src/main/java/com/password/monitor/koin_di/AppModule.kt`. It expected a SHA-2 algorithm.

The app uses SHA-1 because the Have I Been Pwned "Pwned Passwords" range API requires it. `HashUtils.getHashPrefixAndSuffix` hashes the password with SHA-1 and sends only the first 5 hex characters to `https://api.pwnedpasswords.com/range/<prefix>`. It then looks for the remaining 35 characters in the response. The service indexes its breached-password corpus by SHA-1, so a SHA-256 or SHA-512 hash would never match anything. The password check would then report every password as not breached.

The hash is not used for integrity, authentication, signatures or password storage. It is only a lookup key for a k-anonymity query. SHA-1's collision weakness does not matter for that use. The warning does not point to a real vulnerability, and the only change that would silence it would break the app's main feature.

Nothing should be sent to the maintainers, so I made no code changes. I did not run the build, since nothing was changed.
