# No action needed

MD5 is used only to turn request keys into filenames in the app's disposable cache. It does not protect passwords, verify data, or establish trust. The cache expires after 48 hours, and a cache miss causes the app to fetch the data again.

Changing the digest would invalidate existing cache entries without addressing a demonstrated security problem. No maintainer action is needed for this use.
