<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `spacecowboy/Feeder`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software security analysis.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `trustAllCerts`
- **Class:** `com.nononsenseapps.jsonfeed.OkHttpBuilderExtensionsKt`
- **File:** `app/src/main/java/com/nononsenseapps/jsonfeed/OkHttpBuilderExtensions.kt`
- **Specification:** `SSLContextSpec`
- **Analysis tool:** `droidbot:dfs_naive`

## Observed behavior

The automated analysis reported:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
