<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the MessageDigest use in fingerprint

**Repository:** `wolpi/prim-ftpd`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `KeyFingerprintProvider.fingerprint` in `primitiveFTPd/src/org/primftpd/util/KeyFingerprintProvider.java`.

The MD5 literal supplied by calcPubkeyFingerprints reaches KeyFingerprintProvider.fingerprint and is forwarded as hashAlgo to java.security.MessageDigest.getInstance. MD5 is outside the MessageDigestSpec allow-list {SHA-256, SHA-384, SHA-512}.

I have not opened a pull request because the value is fixed by a protocol or another component the code has to work with. Is the value fixed by that protocol or component, or is there room to change it?

If there is room, I can prepare the change and send it for review.

Thanks!
