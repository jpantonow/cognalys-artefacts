<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `Crazy-Marvin/MetadataRemover`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `<clinit>`
- **Class:** `rocks.poopjournal.metadataremover.viewmodel.MainViewModel`
- **File:** `app/src/main/java/rocks/poopjournal/metadataremover/viewmodel/MainViewModel.kt`
- **Specification:** `SecureRandomSpec`
- **Analysis tool:** `RVSec`

## Observed behavior

The dynamic analysis reported:

> the constructor expects a byte array observed to come from a randomized source

However, I have been working locally on a potential solution to this issue and would like to prepare a pull request with my changes. Would you be open to receiving and reviewing it?
