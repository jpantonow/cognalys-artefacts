<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `Crazy-Marvin/MetadataRemover`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `<clinit>`
- **Class:** `rocks.poopjournal.metadataremover.viewmodel.MainViewModel`
- **File:** `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt`
- **Specification:** `SecureRandomSpec`
- **Analysis tool:** `ape`

## Observed behavior

The dynamic analysis reported:

> the constructor expects a byte array observed to come from a randomized source

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
