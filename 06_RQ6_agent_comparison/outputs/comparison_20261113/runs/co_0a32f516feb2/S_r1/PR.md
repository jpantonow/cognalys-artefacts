# Name the HMAC key with the MAC algorithm instead of "RAW" in TOTP

When the TOTP code builds the HMAC key, it creates the key spec with the algorithm name "RAW". "RAW" is the name of a key encoding format, not an algorithm. The documented use of the key spec's algorithm argument is the name of the algorithm the key is for, here the same HMAC name that is passed to the MAC.

This change passes that HMAC name (the existing `crypto` value) to the key spec, so the key is labelled HmacSHA1, HmacSHA256 or HmacSHA512 to match the MAC it is used with. The bytes of the key and the MAC are unchanged. The MAC implementations do not look at the key's algorithm label, so generated codes are identical to before.

I left the SHA-1 default alone on purpose. RFC 6238 and the common authenticator apps default to HMAC-SHA1, and switching it would produce different codes for existing users' secrets. A checker may therefore still flag SHA-1 usage in this method (and may still object to the SHA-1 key label in that case). If you would like to discourage SHA-1 for new entries, that would be a separate product decision.

HOTP has the same "RAW" pattern. I did not touch it here to keep this change small, but I can do the same there if you want.

The project builds: `assembleDebug` succeeded with this change. I did not run the app or compare generated codes by hand.

AI use: this contribution is AI-assisted.
