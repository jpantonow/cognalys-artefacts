<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SecretKeySpec use in fetch

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Issue

---

Hi! I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project about how Android apps use security-sensitive APIs.

While running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs, it flagged `MarketPriceFetcher.fetch` in `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java`.

The governed two-argument `javax.crypto.spec.SecretKeySpec` call receives AES key bytes derived from the application-compiled `R.string.key_lastLegalityUpdate` resource through substring and UTF-8 encoding. Those bytes are constant across observed runs and are neither prepared key material nor randomized material.

I have not opened a pull request because the key is built into the app and the data it opens ships with the app too, so no change inside the app removes the secret without breaking that data. Is keeping this value inside the app intended, or would moving it out of the app (for example behind a server you control) be an option?

If the value can move, I can help with the app side of that change.

Thanks!
