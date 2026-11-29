# No action needed for the backup copy checksum

MD5 is used only during backup export to compare the freshly generated temporary ZIP with the copy read back from the selected destination. A mismatch or an unreadable copy triggers a retry, followed by an error if verification still fails.

This is a transient check for accidental copy corruption. The digest is not stored, accepted from an external source, or used to authenticate backups or verify passwords. MD5's collision weaknesses do not establish a security defect in this use, so this finding does not warrant a maintainer report or code change.
