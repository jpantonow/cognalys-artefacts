The base already uses MessageDigest.getInstance("SHA-256") in the renamed sha256Hash helpers and in exportAsZip, and no MD5 references remain, so nothing was edited.
