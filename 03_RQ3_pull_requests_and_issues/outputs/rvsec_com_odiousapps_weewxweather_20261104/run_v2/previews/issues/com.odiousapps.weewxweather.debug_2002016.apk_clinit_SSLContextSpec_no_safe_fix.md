<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# I found an all-trusting manager in NetworkClient

**Repository:** `evilbunny2008/WeeWXWeatherApp`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged the `NetworkClient` static initializer in `app/src/main/java/com/odiousapps/weewxweather/NetworkClient.java`.

I found that NetworkClient initializes its SSL context with an app-defined trust manager whose certificate checks are empty. The rule expects trust managers produced by a TrustManagerFactory instead.

I didn't open a pull request because replacing the manager could break connections to self-signed servers, and I don't know which trust policy you prefer. Should I preserve the current trust-all behavior or add a way to validate certificates while supporting self-signed servers? If the current behavior is intentional, this issue can simply be closed.

Otherwise I'm happy to work on the validation approach you prefer.

Thanks!
