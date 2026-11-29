# Use SHA-256 to verify exported backup copies

Replace MD5 with SHA-256 when comparing an exported backup with its temporary source. This makes the copy check more resistant to collisions. The digest is only used during export, so existing backups remain compatible.
