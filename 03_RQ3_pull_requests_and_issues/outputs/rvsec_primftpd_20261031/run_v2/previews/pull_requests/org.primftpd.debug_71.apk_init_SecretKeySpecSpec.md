<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove RC4 from default ciphers and reject initialization

**Repository:** `wolpi/prim-ftpd`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2c46d89daf31` |
| Solution revision | `61f086aa08` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `4c44ea6c13d8a4bb76f439316901d258b90c726d` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: the new code no longer uses mode (read by init in sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java; defined at a parameter of init), which the original result depended on.
- compatibility_contract: Review the effect of retiring RC4 on SSH negotiation and legacy peers.
- maintainer_decision: Approve the intentional loss of RC4 interoperability before publishing such a change.
- compatibility_contract: An SSH peer selecting an RC4 cipher expects RC4 semantics. Removing support can prevent connections from legacy peers; substituting another cipher under the same name is not compatible.
- maintainer_decision: A reviewer must decide whether to retire RC4 support despite the potential interoperability change, consistent with RFC 8758.
- Obtain approval for retiring RC4 and the resulting loss of interoperability with RC4-only peers.
- Review all cipher registration and negotiation paths, including custom configurations, to confirm RC4 cannot be advertised as usable. The packet does not establish that SshBuilder covers every path.
- Reviewer test checklist: verify RC4 initialization fails, clears any existing cipher state, and makes neither rejected cryptographic call.
- Reviewer test checklist: verify default negotiation works with supported modern peers and fails cleanly with an RC4-only peer. No test source set is available for a test-file edit.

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

Today, `BaseRC4Cipher.init` resizes the supplied key, creates an `ARCFOUR` `SecretKeySpec`, and initializes an RC4 cipher for encryption or decryption. RVSec reports that `ARCFOUR` is not an accepted `SecretKeySpec` algorithm.

I remove the ARCFOUR factories from `SshBuilder`’s default cipher candidates and make `BaseRC4Cipher.init` clear the cipher and throw. This also resolves RVSec’s report that the `RC4` transformation passed to `SecurityUtils.getCipher` in `init` is not accepted for `Cipher`. The other default candidates and availability filter remain unchanged, and I avoid substituting a different key algorithm into RC4.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java` — `SecurityUtils`

````java
// Deleted: SecurityUtils
````

#### `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java` — `SecretKeySpec`

````java
// Deleted: SecretKeySpec
````

#### `sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java` — `init`

````java
    @Override
    public void init(Mode mode, byte[] key, byte[] iv) throws Exception {
        cipher = null;
        throw new UnsupportedOperationException("RC4 is no longer supported");
    }
````

#### `sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java` — `ARCFOUR imports`

````java
// Deleted: ARCFOUR imports
````

#### `sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java` — `setUpDefaultCiphers`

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
index 1e2c36a..34f12ce 100644
--- a/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java
+++ b/sshd-core-0.14.0/src/org/apache/sshd/SshBuilder.java
@@ -44,8 +44,7 @@ import org.apache.sshd.common.cipher.AES192CBC;
 import org.apache.sshd.common.cipher.AES192CTR;
 import org.apache.sshd.common.cipher.AES256CBC;
 import org.apache.sshd.common.cipher.AES256CTR;
-import org.apache.sshd.common.cipher.ARCFOUR128;
-import org.apache.sshd.common.cipher.ARCFOUR256;
+
 import org.apache.sshd.common.cipher.BlowfishCBC;
 import org.apache.sshd.common.cipher.TripleDESCBC;
 import org.apache.sshd.common.compression.CompressionNone;
@@ -254,8 +253,6 @@ public class SshBuilder {
             avail.add(new AES128CTR.Factory());
             avail.add(new AES192CTR.Factory());
             avail.add(new AES256CTR.Factory());
-            avail.add(new ARCFOUR128.Factory());
-            avail.add(new ARCFOUR256.Factory());
             avail.add(new AES128CBC.Factory());
             avail.add(new TripleDESCBC.Factory());
             avail.add(new BlowfishCBC.Factory());
diff --git a/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java b/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
index 7183ae0..e3cf681 100644
--- a/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
+++ b/sshd-core-0.14.0/src/org/apache/sshd/common/cipher/BaseRC4Cipher.java
@@ -18,9 +18,7 @@
  */
 package org.apache.sshd.common.cipher;
 
-import org.apache.sshd.common.util.SecurityUtils;
 
-import javax.crypto.spec.SecretKeySpec;
 
 /**
  * @author <a href="mailto:dev@mina.apache.org">Apache MINA SSHD Project</a>
@@ -35,20 +33,8 @@ public class BaseRC4Cipher extends BaseCipher {
 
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
+        throw new UnsupportedOperationException("RC4 is no longer supported");
     }
 
 }
````
