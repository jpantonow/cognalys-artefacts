<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Store TLS keys with a KeyStore entry

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `97b5f3b80d25` |
| Solution revision | `e2fa9e9048` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `6c72e89f4eb9a3886ca15f37fc4b4622926d6ce9` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.
- Run the runtime monitor after the KeyStore change and confirm both that the KeyStoreSpec sequence observes setEntry followed by store and whether the independently reported KeyPairSpec observation remains. A further KeyPair remediation requires the resolved event and predicate-propagation evidence, not a trace-shaping rewrite (CLM-004, CLM-005, CLM-006).
- Validate the new-entry path on the Android and relevant PKCS12 providers used for release, including a newly created identity and a pre-existing PKCS12 file written by the legacy setKeyEntry path. The alias must continue to return the X509 certificate and private key through TlsIdentity's later TLS flow (CLM-001, CLM-005, CLM-007).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 97b5f3b80d25
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.

---

In `TlsIdentity.loadOrCreateKeyStore`, I create a PKCS12 `KeyStore`, generate an RSA key pair and certificate when needed, add them to the store, and persist it. RVSec reported that the observed `KeyStore` call sequence was not one it accepts.

I replaced `setKeyEntry` with `setEntry` using `KeyStore.PrivateKeyEntry` and `KeyStore.PasswordProtection`. The alias, generated private key, certificate chain, password, and subsequent store operation remain unchanged, so the surrounding key generation and persistence flow is preserved.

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
            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf<java.security.cert.Certificate>(certificate)),
            KeyStore.PasswordProtection(password)
        )
        FileOutputStream(file).use { store.store(it, password) }
        return store
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
index a821f20..f5c94fc 100644
--- a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
+++ b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
@@ -75,7 +75,11 @@ class TlsIdentity(context: Context) {
         generator.initialize(KEY_SIZE_BITS)
         val keyPair = generator.generateKeyPair()
         val certificate = createCertificate(keyPair.private, keyPair.public)
-        store.setKeyEntry(ALIAS, keyPair.private, password, arrayOf(certificate))
+        store.setEntry(
+            ALIAS,
+            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf<java.security.cert.Certificate>(certificate)),
+            KeyStore.PasswordProtection(password)
+        )
         FileOutputStream(file).use { store.store(it, password) }
         return store
     }
````
