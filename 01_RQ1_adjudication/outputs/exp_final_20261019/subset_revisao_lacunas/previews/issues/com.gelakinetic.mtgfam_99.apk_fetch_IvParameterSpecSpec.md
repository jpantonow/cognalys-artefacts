<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Potential security issue found — would you be open to a pull request?

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MarketPriceFetcher.fetch` in `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java`.

> no randomized source of the iv given to IvParameterSpec(byte[]) was observed

I have a fix for this locally and would like to open a pull request with it. Would you be open to reviewing it?

Thanks!
