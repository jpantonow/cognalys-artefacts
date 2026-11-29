# No action needed for cache filename hashing

MD5 is used only to turn a Radio Browser request path and its parameters into a filename prefixed with `cache_` in the app's private cache directory. Cache reads and writes use the same mapping, and reads discard entries that are at least 48 hours old.

The digest does not protect credentials, verify response integrity, or determine whether a server is trusted. This filename mapping does not rely on cryptographic collision resistance for a security decision. The reported use therefore does not warrant a code change or an issue.
