<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `ConversationListAdapter constructor` in `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java`.

> expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
