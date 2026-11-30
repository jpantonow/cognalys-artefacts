<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `john-tornblom/TVHGuide`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `clearAll`
- **Class:** `org.tvheadend.tvhguide.TVHGuideApplication`
- **File:** `src/org/tvheadend/tvhguide/TVHGuideApplication.java`
- **Specification:** `Collections_SynchronizedCollection`
- **Analysis tool:** `ares`

## Observed behavior

The automated analysis reported:

> Collections_SynchronizedCollection A synchronized collection was accessed in a thread-unsafe manner.

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
