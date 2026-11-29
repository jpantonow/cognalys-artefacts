Reason: correction not generated

The backup export compares freshly computed hashes of the temporary ZIP and its destination in `app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt`. The digest is not stored in the backup. A SHA-256 replacement was drafted, but the prescribed build did not pass: the environment blocked Git hook installation, and a retry failed when Robolectric could not write its download lock. The source changes were reverted because the build could not be verified.
