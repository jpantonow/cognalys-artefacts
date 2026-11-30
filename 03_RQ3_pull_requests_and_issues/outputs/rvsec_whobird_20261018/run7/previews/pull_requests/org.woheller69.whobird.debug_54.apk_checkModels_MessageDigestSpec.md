<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Replace MD5 artifact checks with SHA-256

**Repository:** `woheller69/whoBIRD`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `988de7c1daec` |
| Solution revision | `8717278431` |
| Preview status | `SUPERSEDED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `4d10b874e48f013c86ac31c78f7698acad18360b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 988de7c1daec
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `Downloader.checkModels` in `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java`.

I found that `Downloader` uses MD5 to validate stored and newly downloaded model artifacts before accepting or deleting them. The digest rule accepts exactly SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512, so MD5 does not meet it.

I replaced all four digest calls with SHA-256, updated the three artifact digest constants, and removed the unmatched legacy metadata acceptance path. This preserves the current validation and download handling for the current artifacts while ensuring retained legacy metadata is downloaded again.

I downloaded the 3 files from the URLs in the code and checked that each MD5 matches its expected constant; the new constants are the SHA-256 of those same files. `metaModelV1MD5` matches none of the files the code downloads, so its SHA-256 is unknown and the check against it is dropped; a device that still holds such a file downloads the current one again.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader artifact digest constants`

````java
    static final String model16MD5 = "5c64ba3ffab264ccbfafe784896392051a86be63b0cc507e7683db7df114546b";
    static final String model32MD5 = "55f3e4055b1a13bfa9a2452731d0d34f6a02d6b775a334362665892794165e4c";
    static final String metaModelMD5 ="1226f23fc20362617deb09178f366111b70cf085c2c82893f2814e5acedce6c2";
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.checkModels`

````java
    public static boolean checkModels(final Activity activity) {
        File modelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + modelFILE);
        File metaModelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + metaModelFILE);
        String calcModelMD5 = "";
        String calcMetaModelMD5 = "";
        if (modelFile.exists()) {
            try {
                byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                calcModelMD5 = new BigInteger(1, hash).toString(16);
            } catch (IOException | NoSuchAlgorithmException e) {
                throw new RuntimeException(e);
            }
        }
        if (metaModelFile.exists()) {
            try {
                byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
            } catch (IOException | NoSuchAlgorithmException e) {
                throw new RuntimeException(e);
            }
        }

        if (modelFile.exists() && !(calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5))){modelFile.delete(); downloadModelFinished = false;}
        if (metaModelFile.exists() && !calcMetaModelMD5.equals(metaModelMD5)) {metaModelFile.delete();downloadMetaModelFinished = false;}

        return (calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5)) && calcMetaModelMD5.equals(metaModelMD5);
    }
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels model download validation`

````java
                        byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                        calcModelMD5 = new BigInteger(1, hash).toString(16);
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels metadata download validation`

````java
                        byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                        calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java b/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java
index 6318270..ac0941b 100755
--- a/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java
+++ b/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java
@@ -29,10 +29,9 @@ public class Downloader {
     static final String model16URL = "https://raw.githubusercontent.com/woheller69/whoBIRD-TFlite/master/BirdNET_GLOBAL_6K_V2.4_Model_FP16.tflite";
     static final String model32URL = "https://raw.githubusercontent.com/woheller69/whoBIRD-TFlite/master/BirdNET_GLOBAL_6K_V2.4_Model_FP32.tflite";
     static final String metaModelURL = "https://raw.githubusercontent.com/woheller69/whoBIRD-TFlite/master/BirdNET_GLOBAL_6K_V2.4_MData_Model_V2_FP16.tflite";
-    static final String model16MD5 = "b1c981fe261910b473b9b7eec9ebcd4e";
-    static final String model32MD5 = "6c7c42106e56550fc8563adb31bc120e";
-    static final String metaModelMD5 ="c12c2baafe4d1bb098e65291bfcb2f8c";
-    static final String metaModelV1MD5 ="f1a078ae0f244a1ff5a8f1ccb645c805";
+    static final String model16MD5 = "5c64ba3ffab264ccbfafe784896392051a86be63b0cc507e7683db7df114546b";
+    static final String model32MD5 = "55f3e4055b1a13bfa9a2452731d0d34f6a02d6b775a334362665892794165e4c";
+    static final String metaModelMD5 ="1226f23fc20362617deb09178f366111b70cf085c2c82893f2814e5acedce6c2";
     static long model16Size = 25932528;
     static final long model32Size = 51726412;
     static final long metaModelSize = 14770468;
@@ -50,7 +49,7 @@ public class Downloader {
         if (modelFile.exists()) {
             try {
                 byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
-                byte[] hash = MessageDigest.getInstance("MD5").digest(data);
+                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                 calcModelMD5 = new BigInteger(1, hash).toString(16);
             } catch (IOException | NoSuchAlgorithmException e) {
                 throw new RuntimeException(e);
@@ -59,7 +58,7 @@ public class Downloader {
         if (metaModelFile.exists()) {
             try {
                 byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
-                byte[] hash = MessageDigest.getInstance("MD5").digest(data);
+                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                 calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
             } catch (IOException | NoSuchAlgorithmException e) {
                 throw new RuntimeException(e);
@@ -67,9 +66,9 @@ public class Downloader {
         }
 
         if (modelFile.exists() && !(calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5))){modelFile.delete(); downloadModelFinished = false;}
-        if (metaModelFile.exists() && (!calcMetaModelMD5.equals(metaModelMD5) && !calcMetaModelMD5.equals(metaModelV1MD5))) {metaModelFile.delete();downloadMetaModelFinished = false;}
+        if (metaModelFile.exists() && !calcMetaModelMD5.equals(metaModelMD5)) {metaModelFile.delete();downloadMetaModelFinished = false;}
 
-        return (calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5)) && (calcMetaModelMD5.equals(metaModelMD5) || calcMetaModelMD5.equals(metaModelV1MD5));
+        return (calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5)) && calcMetaModelMD5.equals(metaModelMD5);
     }
 
     public static void downloadModels(final Activity activity, ActivityDownloadBinding binding) {
@@ -119,7 +118,7 @@ public class Downloader {
                     String calcModelMD5="";
                     if (modelFile.exists()) {
                         byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
-                        byte[] hash = MessageDigest.getInstance("MD5").digest(data);
+                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                         calcModelMD5 = new BigInteger(1, hash).toString(16);
                     } else {
                         throw new IOException();  //throw exception if there is no modelFile at this point
@@ -188,7 +187,7 @@ public class Downloader {
                     String calcMetaModelMD5="";
                     if (metaModelFile.exists()) {
                         byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
-                        byte[] hash = MessageDigest.getInstance("MD5").digest(data);
+                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                         calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
                     } else {
                         throw new IOException();  //throw exception if there is no modelFile at this point
````
