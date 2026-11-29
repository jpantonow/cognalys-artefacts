# No action needed for the backup copy checksum

The MD5 helper is used only during ZIP backup export to compare the temporary archive with the destination immediately after copying. Both digests are computed during the same export and discarded; a missing or different digest triggers a retry or an error.

This is a check for accidental copy corruption, not a way to authenticate backups or protect passwords. MD5's collision weakness does not establish a security defect in this use. No code change or issue is warranted for this report.
