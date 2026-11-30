<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in RequestQueueSingleton

**Repository:** `patzly/grocy-android`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `RequestQueueSingleton constructor` in `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java`.

The constructor invokes `SSLContext.getInstance("TLS")`, calls `init(null, null, null)` on that context, and then calls `init(...)` again on the same context. This establishes the reported order violation, Get → Init → Init, rather than the permitted Get → Init → optional Engine sequence.

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code. Is there a constraint on this code I may be missing, and would you be open to a change here?

With your answer I can prepare a change and send it for review.

Thanks!
