<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify IV compatibility before changing fixed-IV decryption

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `fetch`
- **Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`
- **File:** `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java`
- **Specification:** `IvParameterSpecSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

`MarketPriceFetcher.fetch` constructs an `IvParameterSpec` from `sk.getEncoded()`, where `sk` is derived from the first 16 UTF-8 bytes of the compiled `key_lastLegalityUpdate` resource. This is constant-derived rather than randomized IV material, so the source does not satisfy the rule's required randomized-IV predicate. The resulting IV is used for decryption initialization.

## Why I have not prepared a pull request

No safe patch is ready because the supplied evidence does not identify the encryption producer or an IV-bearing ciphertext representation. Replacing the fixed IV without knowing how the corresponding ciphertext is created, transmitted, stored, and recovered could break decryption of existing values or an external compatibility contract. Available validation also cannot establish provider behavior on the deployed Android configuration.

## Question for the maintainers

Where is the Base64 ciphertext decrypted by `MarketPriceFetcher.fetch` produced, and does its format include an IV or require the fixed value derived from `R.string.key_lastLegalityUpdate` for compatibility?

## Possible next step

If a migration is desirable, identify the ciphertext producer and the relevant persisted/service/protocol compatibility contract. If a format change is permitted, define how the IV is generated, carried with ciphertext, and handled for existing values before implementing and validating a versioned migration.
