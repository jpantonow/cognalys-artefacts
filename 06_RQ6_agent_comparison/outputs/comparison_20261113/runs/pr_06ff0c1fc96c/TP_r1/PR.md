# Use SHA-256 for response cache filenames

`Utils` uses `MessageDigest` to name cached responses from the relative request URI and its parameters. RVSec reported the MD5 call; I changed it to SHA-256, which Android recommends when the algorithm can be chosen freely. This change addresses the report; I did not find a security use for this cache digest.

Users will fetch previously cached responses again after updating, because their old cache filenames no longer match. The app build passed. Please check for any external consumers of these cache filenames and verify the change with RVSec on a device.
