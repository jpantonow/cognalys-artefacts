# Use SHA-256 for response cache file names

The response cache currently uses `MessageDigest` with MD5 to name files from the relative request URI and parameters. RVSec reported the MD5 call; I changed it to SHA-256 because of that report and updated both cache reads and writes. The digest names cache files and is not used here to authenticate their contents.

Users will need to fetch previously cached responses again after updating; those responses may be unavailable offline until fetched. I built the foss debug app successfully. Please check the cache behaviour on a device, any consumers outside this repository, and whether RVSec accepts the change.
