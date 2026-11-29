# No action needed for the backup copy checksum

The MD5 helper is used only to compare a locally generated backup ZIP with the copy read back from the selected export destination. Both digests are computed during the same export, and a missing or unequal digest triggers a retry or failure.

This checks for accidental copy errors; it does not authenticate a backup, verify an untrusted download, or protect passwords. MD5's collision weakness does not establish a vulnerability in this use: the source archive is already fixed when the copy is checked. Replacing the digest would not authenticate the destination or protect the backup from later modification. No code change or maintainer report is warranted for this finding.
