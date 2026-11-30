<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify the IV compatibility contract for TCGP price decryption

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `fetch`
- **Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`
- **File:** `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java`
- **Specification:** `IvParameterSpecSpec`
- **Analysis tool:** `ape`

## What the analysis found

The analysis reports that `IvParameterSpec(sk.getEncoded())` does not satisfy the CrySL rule's required observed randomized-IV predicate. This IV is established to flow to `Cipher.init` for decryption; the available evidence does not establish encryption use or a runtime cryptographic exploit.

## Why I have not prepared a pull request

No safe change is ready because replacing or randomizing the decryption IV could make existing, stored, or remotely produced ciphertext undecryptable. The required producer and legacy-ciphertext compatibility contract is not available in the evidence.

## Question for the maintainers

What ciphertext producer and ciphertext/IV representation does `MarketPriceFetcher.fetch` need to support, and is the IV derived from `sk.getEncoded()` required by that contract?

## Possible next step

If a migration is desirable, confirm the applicable ciphertext producer and IV representation, including any legacy formats. If the contract permits a revised IV source, define a compatible migration or versioning approach before implementing a change.
