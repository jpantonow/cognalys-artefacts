<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Retire RC4 cipher support in SSH

**Repository:** `wolpi/prim-ftpd`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2c46d89daf31` |
| Solution revision | `c5cd84fe18` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `559bde3b677e8c3cac6c468a5cd4a03193fec939` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: the new code no longer uses mode (read by init in sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java; defined at a parameter of init); key (read by init in sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java; defined at a parameter of init), which the original result depended on.
- Maintainer decision: Approve retiring RC4 support despite the loss of interoperability with peers that require it.
- compatibility_contract: Review the effect of retiring RC4 on SSH negotiation and legacy peers.
- maintainer_decision: Approve the intentional loss of RC4 interoperability before publishing such a change.
- compatibility_contract: An SSH peer selecting an RC4 cipher expects RC4 semantics. Removing support can prevent connections from legacy peers; substituting another cipher under the same name is not compatible.
- maintainer_decision: A reviewer must decide whether to retire RC4 support despite the potential interoperability change, consistent with RFC 8758.
- Obtain approval for retiring RC4 interoperability, including explicitly configured RC4 ciphers and RC4-only peers.
- Review remaining negotiation and configuration paths for RC4; complete caller coverage is not established.
- Reviewer test checklist: verify that RC4 initialization fails and leaves no usable cipher state. No test-source set is available for a test-file edit.
- Reviewer integration checklist: verify negotiation with modern peers and the intended failure for an RC4-only peer.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 2c46d89daf31
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: Review the effect of retiring RC4 on SSH negotiation and legacy peers.
- code_evidence_missing: The packet does not establish the registration or negotiation sites that would need to change to retire RC4, and caller resolution is partial.
- compatibility_contract: An SSH peer selecting an RC4 cipher expects RC4 semantics. Removing support can prevent connections from legacy peers; substituting another cipher under the same name is not compatible.

---

`BaseRC4Cipher.init` currently initializes RC4 with the supplied key, and `SshBuilder.setUpDefaultCiphers` offers Arcfour variants by default. RVSec reported that the `SecretKeySpec` call uses `ARCFOUR`, which its rule rejects. RFC 8758 prohibits Arcfour and RC4 in SSH, including the RFC 4345 variants.

I changed initialization to clear the existing cipher and throw, and removed the Arcfour factories from the defaults while retaining the other ciphers and their availability checks. This also removes the reported `Cipher` transformation violation in `init`. Peers that support only RC4 will no longer negotiate with the default configuration.

I chose to retire RC4 support rather than retain interoperability with peers that require it.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java` — `imports`

````java
// Deleted: imports
````

#### `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java` — `BaseRC4Cipher.init`

````java
    @Override
    public void init(Mode mode, byte[] key, byte[] iv) throws Exception {
        cipher = null;
        throw new UnsupportedOperationException("RC4 is not supported");
    }
````

#### `sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java` — `ARCFOUR128 and ARCFOUR256 imports`

````java
// Deleted: ARCFOUR128 and ARCFOUR256 imports
````

#### `sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java` — `BaseBuilder.setUpDefaultCiphers`

````java
        protected static List<NamedFactory<Cipher>> setUpDefaultCiphers() {
            List<NamedFactory<Cipher>> avail = new LinkedList<NamedFactory<Cipher>>();
            avail.add(new AES128CTR.Factory());
            avail.add(new AES192CTR.Factory());
            avail.add(new AES256CTR.Factory());
            avail.add(new AES128CBC.Factory());
            avail.add(new TripleDESCBC.Factory());
            avail.add(new BlowfishCBC.Factory());
            avail.add(new AES192CBC.Factory());
            avail.add(new AES256CBC.Factory());

            for (Iterator<NamedFactory<Cipher>> i = avail.iterator(); i.hasNext(); ) {
                final NamedFactory<Cipher> f = i.next();
                try {
                    final Cipher c = f.create();
                    final byte[] key = new byte[c.getBlockSize()];
                    final byte[] iv = new byte[c.getIVSize()];
                    c.init(Cipher.Mode.Encrypt, key, iv);
                } catch (InvalidKeyException e) {
                    i.remove();
                } catch (Exception e) {
                    i.remove();
                }
            }
            return avail;
        }
````

### Unified diff

````diff
diff --git a/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java b/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java
index 1e2c36a..99dc5e5 100644
--- a/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java
+++ b/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java
@@ -44,8 +44,6 @@ import org.apache.sshd.common.cipher.AES192CBC;
 import org.apache.sshd.common.cipher.AES192CTR;
 import org.apache.sshd.common.cipher.AES256CBC;
 import org.apache.sshd.common.cipher.AES256CTR;
-import org.apache.sshd.common.cipher.ARCFOUR128;
-import org.apache.sshd.common.cipher.ARCFOUR256;
 import org.apache.sshd.common.cipher.BlowfishCBC;
 import org.apache.sshd.common.cipher.TripleDESCBC;
 import org.apache.sshd.common.compression.CompressionNone;
@@ -254,8 +252,6 @@ public class SshBuilder {
             avail.add(new AES128CTR.Factory());
             avail.add(new AES192CTR.Factory());
             avail.add(new AES256CTR.Factory());
-            avail.add(new ARCFOUR128.Factory());
-            avail.add(new ARCFOUR256.Factory());
             avail.add(new AES128CBC.Factory());
             avail.add(new TripleDESCBC.Factory());
             avail.add(new BlowfishCBC.Factory());
diff --git a/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java b/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
index 7183ae0..83a3b73 100644
--- a/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
+++ b/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
@@ -18,10 +18,6 @@
  */
 package org.apache.sshd.common.cipher;
 
-import org.apache.sshd.common.util.SecurityUtils;
-
-import javax.crypto.spec.SecretKeySpec;
-
 /**
  * @author <a href="mailto:dev@mina.apache.org">Apache MINA SSHD Project</a>
  */
@@ -35,20 +31,8 @@ public class BaseRC4Cipher extends BaseCipher {
 
     @Override
     public void init(Mode mode, byte[] key, byte[] iv) throws Exception {
-        key = resize(key, bsize);
-        try {
-            cipher = SecurityUtils.getCipher(transformation);
-            cipher.init((mode == Mode.Encrypt ? javax.crypto.Cipher.ENCRYPT_MODE : javax.crypto.Cipher.DECRYPT_MODE),
-                    new SecretKeySpec(key, algorithm));
-
-            byte[] foo = new byte[1];
-            for (int i = 0; i < SKIP_SIZE; i++) {
-                cipher.update(foo, 0, 1, foo, 0);
-            }
-        } catch (Exception e) {
-            cipher = null;
-            throw e;
-        }
+        cipher = null;
+        throw new UnsupportedOperationException("RC4 is not supported");
     }
 
 }
````
