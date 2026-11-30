<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecretKeyFactory use in encryptKey

**Repository:** `thuryn/your-local-weather`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `GeneralPreferenceFragment.encryptKey` in `app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java`.

SecretKeyFactory.getInstance receives PBKDF2WithHmacSHA1, which is absent from the reported constraint's allowlist. The same value was observed at the call. [C1, C2, C3; SRC-001, SPEC-001, RUN-001].

I have not opened a pull request because every version I wrote changed what the app does in a case it handles today. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
