# No action needed for cache filename hashing

MD5 is used only to turn an API request's relative path and query parameters into a filename in the app's cache directory. The digest is shared by cache reads and writes; it does not authenticate responses, verify content integrity, protect credentials, or make TLS decisions.

The cached radio API responses are reused for up to 48 hours. No security decision depends on the digest, and the reviewed call sites do not establish an exploitable collision scenario. Changing the algorithm would change existing cache filenames without addressing a demonstrated security problem, so no pull request or issue is warranted.
