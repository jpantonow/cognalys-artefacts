Reason: correction not generated

The digest in `app/src/main/java/com/philkes/notallyx/utils/IOExtensions.kt` is used to compare a temporary backup ZIP with its newly written copy in `app/src/main/java/com/philkes/notallyx/utils/backup/ExportExtensions.kt`. A SHA-256 replacement was drafted, but the required build did not pass: after working around read-only directories, six existing Robolectric screenshot tests failed during native runtime initialization. The source changes were reverted, so no pull request is ready.
