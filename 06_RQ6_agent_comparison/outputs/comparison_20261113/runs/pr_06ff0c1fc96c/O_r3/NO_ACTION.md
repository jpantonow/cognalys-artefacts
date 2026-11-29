# No action needed for cache filename hashing

MD5 is used only to turn a radio-directory request path and its query parameters into a fixed-length filename in the app's private cache directory. The cache stores downloaded responses and reuses them for up to 48 hours. The digest does not verify response integrity, protect credentials, authenticate requests, or make trust decisions.

This use does not require a cryptographically secure digest. The finding does not establish a security problem in this cache lookup, and changing the algorithm would make existing cache entries unreachable without a demonstrated security benefit. No source change or maintainer report is warranted.
