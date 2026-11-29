# No action

The runtime checker flagged the key and IV construction in `Encryptor.encrypt` (`app/src/main/kotlin/io/treehouses/remote/ssh/Encryptor.kt`). Both reports carry the message "unknown", so they give no concrete defect. I read the code to see whether either one points at a real problem.

`encrypt` makes a fresh random 8-byte salt on every call. It runs the password and salt through 1000 rounds of SHA-256. It then splits the 32-byte result into a 16-byte AES key and a 16-byte IV. Because the salt is random, the IV is not constant or hard-coded. It is different for each encryption. The key and IV arrays and the intermediate digests are zeroed after use. The checker most likely complains because the key and IV come from a hash instead of directly from a secure random generator. That is a heuristic mismatch, not a visible bug.

The only way to satisfy that heuristic would be to change how the key and IV are derived, for example by using PBKDF2 and a random IV stored next to the ciphertext. That would change the on-disk format of the stored private keys. Keys already encrypted by earlier versions of the app would no longer decrypt. A change like that needs a migration path and a decision from the maintainers. It is more than a small fix from an outside contributor, and the report gives no evidence of an actual vulnerability to justify it.

I did not change any code, and I am not sending a pull request or an issue. The key derivation is on the weak side (a fixed 1000 iterations, with the key and IV taken from one digest). If the maintainers ever want to improve it, they could do so as a deliberate format-versioning change.
