# Use SHA-256 for feed cache filenames

`Utils` currently uses `MessageDigest` with MD5 to name cache files from a relative feed URI and its parameters. RVSec reported the MD5 call, so I changed it to SHA-256 and updated the cache reader and writer to use the renamed helper. The digest names cache files rather than verifying their contents.

Users will need to fetch previously cached feeds again, and those feeds may be unavailable offline until a fetch succeeds. The FOSS debug app builds; I did not run tests. Please check the behavior on a device and whether RVSec accepts the change, as well as any consumers of the cache files outside this repository.
