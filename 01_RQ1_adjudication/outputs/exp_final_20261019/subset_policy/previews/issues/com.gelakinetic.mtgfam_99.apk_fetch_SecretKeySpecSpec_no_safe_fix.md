<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecretKeySpec use in fetch

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `fetch`
- **Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`
- **File:** `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java`
- **Specification:** `SecretKeySpecSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

MarketPriceFetcher.fetch converts the application-compiled R.string.key_lastLegalityUpdate value to bytes and passes those constant bytes directly as keyMaterial to the governed two-argument SecretKeySpec constructor. This material is neither generated/randomized nor prepared key material, violating the rule's required preparedKeyMaterial[keyMaterial] || randomized[keyMaterial] predicate.

## Why I have not prepared a pull request

I have not opened a pull request because I could not find a change that keeps the current behaviour intact and still builds cleanly with the rest of the code.

## Question for the maintainers

Which of the current behaviours above must stay as they are, and would you accept a migration for the rest?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that keeps what must stay and send it for review.
