# Use SHA-256 for feed cache filenames

Today `Utils` hashes the relative feed URI and parameters with `MessageDigest` to name cached responses. RVSec reported the use of MD5 at that call. I switched the cache reader and writer to SHA-256 because Android recommends SHA-2; the digest is used for cache filenames rather than a security check.

Users will need to fetch previously cached feeds again after updating, and those feeds may be unavailable offline until fetched. Earlier app versions cannot use the new cache filenames. The foss debug app build passed; I did not run tests. Please check the cache behavior on a device and whether RVSec accepts the change.
