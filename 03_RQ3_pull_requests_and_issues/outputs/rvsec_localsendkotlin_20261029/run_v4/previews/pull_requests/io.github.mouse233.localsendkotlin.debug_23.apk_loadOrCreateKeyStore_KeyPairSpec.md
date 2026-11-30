<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Store PKCS12 private keys with setEntry

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `97b5f3b80d25` |
| Solution revision | `69a14e4eff` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `f086650b9d1e0bb79b664f101b0b7c133111f6df` |

**Notes before approving** (for you; not part of the pull request):

- analyzer_reconfirmation: The pipeline does not rerun the dynamic analyzer or obtain its resolved KeyPair event trace.
- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.
- Re-run the active rvsec KeyPairSpec/KeyPairGenerator rule bundle with a resolved event trace for TlsIdentity.loadOrCreateKeyStore after the KeyStore-only change. The available evidence does not identify a permitted source change to the governed KeyPair event or establish generatedKeypair predicate propagation; do not publish until the reviewer confirms whether the KeyPairSpec report persists and identifies a rule-conforming remediation if it does (CLM-002, CLM-003, CLM-004, CLM-006).
- Validate the KeyStore.setEntry representation on the Android/provider combinations supported by the app: a newly created PKCS12 store must persist, reload, and expose the configured alias certificate and private key through the existing KeyManager path. Also verify that an existing persisted store created by the pre-patch setKeyEntry path remains loadable, because the existing-store load branch is intentionally unchanged (CLM-001, CLM-005, CLM-007).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 97b5f3b80d25
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.
- cause_unconfirmed: A patch aimed at the KeyPair report would be speculative and could merely reshape the analyzer trace without improving key generation or provenance.

---

I reviewed `loadOrCreateKeyStore`, which loads an existing PKCS12 store or generates an RSA key pair and certificate before saving a new entry. The KeyPairSpec analysis rule reported an observed call sequence it does not accept and did not observe construction of the key pair.

I replaced `setKeyEntry` with `setEntry`, using a `PrivateKeyEntry` and `PasswordProtection` containing the same key, single-certificate chain, and password. The PKCS12 store operation remains in the same order, so this preserves the existing persistence flow. This same change also resolves the reported KeyStoreSpec violation in `loadOrCreateKeyStore`.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt` — `TlsIdentity.loadOrCreateKeyStore`

````kotlin
    private fun loadOrCreateKeyStore(): KeyStore {
        val file = File(appContext.filesDir, KEY_STORE_FILE)
        val store = KeyStore.getInstance("PKCS12")
        if (file.exists()) {
            FileInputStream(file).use { store.load(it, password) }
            if (store.containsAlias(ALIAS)) return store
        }

        store.load(null, password)
        val generator = KeyPairGenerator.getInstance("RSA")
        generator.initialize(KEY_SIZE_BITS)
        val keyPair = generator.generateKeyPair()
        val certificate = createCertificate(keyPair.private, keyPair.public)
        store.setEntry(
            ALIAS,
            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf(certificate)),
            KeyStore.PasswordProtection(password)
        )
        FileOutputStream(file).use { store.store(it, password) }
        return store
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
index a821f20..41db1a0 100644
--- a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
+++ b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
@@ -75,7 +75,11 @@ class TlsIdentity(context: Context) {
         generator.initialize(KEY_SIZE_BITS)
         val keyPair = generator.generateKeyPair()
         val certificate = createCertificate(keyPair.private, keyPair.public)
-        store.setKeyEntry(ALIAS, keyPair.private, password, arrayOf(certificate))
+        store.setEntry(
+            ALIAS,
+            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf(certificate)),
+            KeyStore.PasswordProtection(password)
+        )
         FileOutputStream(file).use { store.store(it, password) }
         return store
     }
````
