<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `binwiederhier/ntfy-android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software security analysis.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `scrub`
- **Class:** `io.heckel.ntfy.util.Log`
- **File:** `app/src/main/java/io/heckel/ntfy/util/Log.kt`
- **Specification:** `Collections_SynchronizedMap`
- **Analysis tool:** `ape`

## Observed behavior

The automated analysis reported:

> Collections_SynchronizedMap A collection view of a synchronized map was accessed in a thread-unsafe manner.

This finding was produced by an automated dynamic analysis tool and may depend on the application’s execution context.

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
