# No action

MD5 is used only to compare a newly created backup ZIP with the copy just written to its destination. The digest is not stored, used for authentication, or relied on to verify a backup on restore. It provides a check for accidental copy errors in this workflow; changing it would not authenticate the backup or protect it from later modification.
