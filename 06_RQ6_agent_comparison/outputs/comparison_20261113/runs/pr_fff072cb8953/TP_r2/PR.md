# Use SHA-256 to compare exported backup copies

The backup export uses Java's `MessageDigest` to hash the temporary ZIP and the copy written to the selected location, then compares the results. RVSec reported the MD5 call; I changed both calculations to SHA-256 and updated the helper names and diagnostics. This change responds to the RVSec report; the comparison does not authenticate a backup, and the ZIP format is unchanged.

The configured build check passed `:app:testDebugUnitTest`. Please check RVSec's result on a device and whether anything outside this repository calls the renamed helpers.
