<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in buildSSLFactory — would you be open to a pull request?

**Repository:** `0xZhangKe/Fread`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `GlobalOkHttpClient.buildSSLFactory` in `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt`.

> expecting one of TLSV1.2,TLSV1.3,TLS but found SSL

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
