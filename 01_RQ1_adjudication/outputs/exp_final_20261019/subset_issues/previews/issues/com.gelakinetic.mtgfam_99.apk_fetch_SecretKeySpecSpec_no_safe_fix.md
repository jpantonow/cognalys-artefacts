<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Packaged AES key material is used for access-token decryption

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

The governed SecretKeySpec(byte[], String) call in MarketPriceFetcher.fetch receives AES key bytes derived from a compiled application resource using substring(...).getBytes(...). The finalized analysis found that this material is neither prepared from Key.getEncoded() nor randomized, so it does not satisfy the applicable rule predicate. No specific runtime security impact beyond this confirmed rule violation has been established.

## Why I have not prepared a pull request

No behavior-preserving secure replacement can be prepared from the available repository evidence. The existing packaged key and derived IV decrypt three embedded values used in access-token acquisition, but the evidence does not identify a secure provisioning source, backend interface, ciphertext producer, or migration contract. Build and test validation would not verify live credential or endpoint behavior.

## Question for the maintainers

Which authorized credential/key-provisioning model should replace the packaged AES material while preserving or migrating the three existing encrypted values and their access-token/endpoint behavior?

## Possible next step

If a migration is desirable, have a maintainer choose and authorize the replacement credential/key-provisioning approach, then define the corresponding ciphertext and access-token migration or compatibility contract before implementing a change.
