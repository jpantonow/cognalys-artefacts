# Use SHA-256 to verify exported backup copies

Compare the temporary backup and exported copy using SHA-256 instead of MD5. This makes the copy check more resistant to collisions without changing the backup format.

The supplied build check could not complete because installing the Git hook requires writing to the read-only `.git` directory.

The focused hash tests passed with the Git hook task skipped.
