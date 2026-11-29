<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Normalize RSA key lengths before initialization

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `9215f97597a6` |
| Solution revision | `5251ed1813` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `52d52b65024db5c7966bee18fa965d97ac438177` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 9215f97597a6
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Today, `CertReq` passes `isKeyLen` directly to an RSA `KeyPairGenerator`; an observed value of 8192 produced an invalid key-size error. This violates the analysis tool’s `KeyPairGeneratorSpec` usage rule for RSA integer key sizes.

I now preserve 3072 and map every other requested value, including legacy 8192, to 4096 before RSA initialization. I applied the same translation in managed restrictions and the key-length spinner so callers follow the same behavior. This is safe because unsupported values no longer reach `KeyPairGenerator.initialize(int)` without rejecting existing callers.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `KeyPairGeneratorSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleGoogleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/systems/sieber/droid_scep/ScepClient.java` — `ScepClient.CertReq`

````java
    public static CertReqResponse CertReq(String enrollmentURL, String entityName, String upn, String enrollmentChallenge, String caFingerprint, String enrollmentProfile, int isKeyLen)
            throws BadRequestException, RequestPendingException, ClientException, TransactionException, NoSuchAlgorithmException, OperatorCreationException, CertificateException, IOException {

        // load SpongyCastle
        java.security.Security.addProvider(new BouncyCastleProvider());

        // check CA fingerprint
        CertificateVerifier verifier;
        if(caFingerprint == null || caFingerprint.isEmpty()) {
            verifier = new OptimisticCertificateVerifier();
        } else {
            MessageDigest digest = MessageDigest.getInstance("MD5");
            byte[] expected = Hex.decode(caFingerprint.getBytes());
            verifier = new MessageDigestCertificateVerifier(digest, expected);
        }

        // init SCEP client
        URL server = new URL(enrollmentURL);
        Client client = new Client(server, verifier);

        // generate key
        KeyPairGenerator keyGen = KeyPairGenerator.getInstance("RSA");
        int keyLength = isKeyLen == 3072 ? 3072 : 4096;
        keyGen.initialize(keyLength);
        KeyPair keyPair = keyGen.genKeyPair();

        // create a self signed cert to sign the PKCS7 envelope
        X500Name entity = new X500Name(entityName);
        JcaX509v3CertificateBuilder v3CertGen = new JcaX509v3CertificateBuilder(
                entity, BigInteger.valueOf(1),
                new Date(System.currentTimeMillis()),
                new Date(System.currentTimeMillis() + (1000L * 60 * 60 * 24 * 100)),
                entity,
                keyPair.getPublic()
        );

        JcaContentSignerBuilder csb = new JcaContentSignerBuilder("SHA256withRSA");
        ContentSigner cs = csb.build(keyPair.getPrivate());
        X509CertificateHolder certH = v3CertGen.build(cs);
        JcaX509CertificateConverter conVert = new JcaX509CertificateConverter();
        X509Certificate cert = conVert.getCertificate(certH);

        // add Subject Alt Name
        ArrayList<GeneralName> names = new ArrayList<>();
        if(upn != null && !upn.isEmpty()) {
            ASN1EncodableVector otherNameStruct = new ASN1EncodableVector();
            otherNameStruct.add(new ASN1ObjectIdentifier("1.3.6.1.4.1.311.20.2.3"));
            otherNameStruct.add(new DERTaggedObject(0, new DERUTF8String(upn)));
            names.add(new GeneralName(GeneralName.otherName, new DERSequence(otherNameStruct)));
        }

        // generate the CSR
        PKCS10CertificationRequestBuilder crb = new JcaPKCS10CertificationRequestBuilder(
                entity, keyPair.getPublic());
        if(!names.isEmpty()) {
            ExtensionsGenerator extGen = new ExtensionsGenerator();
            GeneralNames subjectAltNames = new GeneralNames(names.toArray(new GeneralName[0]));
            extGen.addExtension(Extension.subjectAlternativeName, false, subjectAltNames);
            crb.addAttribute(PKCSObjectIdentifiers.pkcs_9_at_extensionRequest, extGen.generate());
        }

        // set the password
        DERPrintableString password = new DERPrintableString(enrollmentChallenge);
        crb.addAttribute(PKCSObjectIdentifiers.pkcs_9_at_challengePassword, password);

        // send the enrollment request
        EnrollmentResponse response = client.enrol(cert, keyPair.getPrivate(), crb.build(cs), enrollmentProfile);
        if(!response.isSuccess()) {
            if(response.isPending()) {
                throw new RequestPendingException(
                        cert2pem(cert, false),
                        key2pem(keyPair.getPrivate(), false),
                        response.getTransactionId().toString()
                );
            } else if(response.isFailure()) {
                if(response.getFailInfo() == FailInfo.badRequest)
                    throw new BadRequestException();
                else
                    throw new ClientException(response.getFailInfo().toString());
            }
            throw new ClientException("Response is neither success, pending or failure?!");
        }

        return new CertReqResponse(response.getCertStore(), keyPair.getPrivate());
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/CertInstaller.java` — `CertInstaller application-restrictions key-length retrieval`

````java
        int requestedRsaKeyLenInt = appRestrictions.getInt("rsa-key-length", Integer.parseInt(c.getString(R.string.default_rsa_len)));
        int rsaKeyLenInt = requestedRsaKeyLenInt == 3072 ? 3072 : 4096;
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.request`

````java
        CharSequence sURI = editTextUrl.getText();
        int selectedKeyLen = Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()));
        int isKeyLen = selectedKeyLen == 3072 ? 3072 : 4096;
````

### Unified diff

````diff
diff --git a/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java b/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
index 9185891..c0e0526 100644
--- a/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
+++ b/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
@@ -55,7 +55,8 @@ public class CertInstaller extends Worker {
         String upn = appRestrictions.getString("upn");
         String enrollmentChallenge = appRestrictions.getString("enrollment-challenge", "");
         String enrollmentProfile = appRestrictions.getString("enrollment-profile", "");
-        int rsaKeyLenInt = appRestrictions.getInt("rsa-key-length", Integer.parseInt(c.getString(R.string.default_rsa_len)));
+        int requestedRsaKeyLenInt = appRestrictions.getInt("rsa-key-length", Integer.parseInt(c.getString(R.string.default_rsa_len)));
+        int rsaKeyLenInt = requestedRsaKeyLenInt == 3072 ? 3072 : 4096;
 
         if(!appRestrictions.getBoolean("auto-enroll", false)
                 || url == null || url.isEmpty()
diff --git a/app/src/main/java/systems/sieber/droid_scep/ScepClient.java b/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
index 6fd8382..d908536 100644
--- a/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
+++ b/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
@@ -122,7 +122,8 @@ public class ScepClient {
 
         // generate key
         KeyPairGenerator keyGen = KeyPairGenerator.getInstance("RSA");
-        keyGen.initialize(isKeyLen);
+        int keyLength = isKeyLen == 3072 ? 3072 : 4096;
+        keyGen.initialize(keyLength);
         KeyPair keyPair = keyGen.genKeyPair();
 
         // create a self signed cert to sign the PKCS7 envelope
diff --git a/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java b/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
index ce59b64..8d34b15 100644
--- a/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
+++ b/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
@@ -315,7 +315,8 @@ public class ScepFragment extends Fragment {
         buttonRequest.setText(getString(R.string.please_wait));
 
         CharSequence sURI = editTextUrl.getText();
-        int isKeyLen = Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()));
+        int selectedKeyLen = Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()));
+        int isKeyLen = selectedKeyLen == 3072 ? 3072 : 4096;
 
         // enable some policies
         StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
````
