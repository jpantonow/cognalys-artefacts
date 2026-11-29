# No action needed for cache filename hashing

MD5 is used only to turn an API request path and its parameters into a filename in the app's private cache directory. The cached responses are reused for up to 48 hours. The digest does not authenticate responses, verify their integrity, protect credentials, or participate in TLS.

This use does not require a cryptographically secure digest. Replacing MD5 would change cache filenames and cause existing entries to be missed without addressing a demonstrated security problem. No code change or issue is warranted for this finding.
