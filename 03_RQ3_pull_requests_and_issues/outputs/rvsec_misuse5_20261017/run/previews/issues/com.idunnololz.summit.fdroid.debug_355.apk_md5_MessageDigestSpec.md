<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `idunnololz/summit`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `md5`
- **Class:** `com.idunnololz.summit.cache.SimpleDiskCache`
- **File:** `app/src/main/java/com/idunnololz/summit/cache/SimpleDiskCache.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## Observed behavior

The dynamic analysis reported:

> the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
