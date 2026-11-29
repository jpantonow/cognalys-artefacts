# Use SHA-256 to compare exported backup copies

Today the backup export uses `MessageDigest` with MD5 to compare the temporary ZIP with the copy written to the selected destination. RVSec reported the MD5 call, so I switched both calculations to SHA-256 and updated the helper names and error messages. MD5 has known collision weaknesses; I haven't established a security impact in this copy check.

The debug unit tests pass through the build check after disabling the local Git-hook installation and giving Robolectric a writable test home. Please check the export on a device and rerun RVSec; I could not check callers outside this repository.
