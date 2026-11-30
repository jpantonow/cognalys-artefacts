<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `paroj/DSub2000`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `RESTMusicService constructor` in `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java`.

> the TrustManager[] given to SSLContext.init holds a manager of a class the application defines and was not observed coming from a TrustManagerFactory

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
