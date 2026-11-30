<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecureRandom use in <clinit>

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

## What the analysis found

The companion-object initializer invokes java.security.SecureRandom(byte[]) with UTF-8 bytes derived from the compiled literal "75rgu86gr59ht86". That argument is not randomized material, while the governing rule requires randomized[seed] before this constructor event.

## Why I have not prepared a pull request

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
