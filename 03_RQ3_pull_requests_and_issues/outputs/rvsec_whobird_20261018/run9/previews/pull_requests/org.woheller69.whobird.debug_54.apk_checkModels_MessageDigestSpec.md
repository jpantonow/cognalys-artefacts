<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Switch downloader integrity checks to SHA-256

**Repository:** `woheller69/whoBIRD`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `988de7c1daec` |
| Solution revision | `d497ca258a` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `f2f8d852d1a1911ab5ade25ecf5257bb501c465c` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 988de7c1daec
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `Downloader.checkModels` in `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java`.

I found that `Downloader` currently hashes existing and downloaded model files with MD5. This conflicts with the MessageDigest rule, which accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512.

I switched all four digest calls and the matching constants to SHA-256, and removed the unmatched legacy metadata MD5 check. Existing mismatch deletion, error reporting, and completion behavior remain unchanged.

I downloaded the 3 files from the URLs in the code: each one’s MD5 matches a constant, and the new values are their SHA-256. `metaModelV1MD5` matches none of them, so I removed its check: a device that still has such a file will delete it and download the current one once.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader expected artifact digest constants`

````java
    static final String model16SHA256 = "5c64ba3ffab264ccbfafe784896392051a86be63b0cc507e7683db7df114546b";
    static final String model32SHA256 = "55f3e4055b1a13bfa9a2452731d0d34f6a02d6b775a334362665892794165e4c";
    static final String metaModelSHA256 ="1226f23fc20362617deb09178f366111b70cf085c2c82893f2814e5acedce6c2";
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.checkModels`

````java
    public static boolean checkModels(final Activity activity) {
        File modelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + modelFILE);
        File metaModelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + metaModelFILE);
        String calcModelSHA256 = "";
        String calcMetaModelSHA256 = "";
        if (modelFile.exists()) {
            try {
                byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                calcModelSHA256 = new BigInteger(1, hash).toString(16);
            } catch (IOException | NoSuchAlgorithmException e) {
                throw new RuntimeException(e);
            }
        }
        if (metaModelFile.exists()) {
            try {
                byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                calcMetaModelSHA256 = new BigInteger(1, hash).toString(16);
            } catch (IOException | NoSuchAlgorithmException e) {
                throw new RuntimeException(e);
            }
        }

        if (modelFile.exists() && !(calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256))){modelFile.delete(); downloadModelFinished = false;}
        if (metaModelFile.exists() && !calcMetaModelSHA256.equals(metaModelSHA256)) {metaModelFile.delete();downloadMetaModelFinished = false;}

        return (calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256)) && calcMetaModelSHA256.equals(metaModelSHA256);
    }
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels model download digest calculation`

````java
                    String calcModelSHA256="";
                    if (modelFile.exists()) {
                        byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                        calcModelSHA256 = new BigInteger(1, hash).toString(16);
                    } else {
                        throw new IOException();  //throw exception if there is no modelFile at this point
                    }
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels model download digest validation`

````java
                    if (!(calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256) )){
                        modelFile.delete();
                        downloadModelFinished = false;
                        activity.runOnUiThread(() -> {
                            Toast.makeText(activity, activity.getResources().getString(R.string.error_download), Toast.LENGTH_SHORT).show();
                        });
                    } else {
                        downloadModelFinished = true;
                        activity.runOnUiThread(() -> {
                            if (downloadModelFinished && downloadMetaModelFinished) binding.buttonStart.setVisibility(View.VISIBLE);
                        });
                    }
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels metadata download digest calculation`

````java
                    String calcMetaModelSHA256="";
                    if (metaModelFile.exists()) {
                        byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
                        calcMetaModelSHA256 = new BigInteger(1, hash).toString(16);
                    } else {
                        throw new IOException();  //throw exception if there is no modelFile at this point
                    }
````

#### `app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java` — `Downloader.downloadModels metadata download digest validation`

````java
                    if (!calcMetaModelSHA256.equals(metaModelSHA256)){
                        metaModelFile.delete();
                        downloadMetaModelFinished = false;
                        activity.runOnUiThread(() -> {
                            Toast.makeText(activity, activity.getResources().getString(R.string.error_download), Toast.LENGTH_SHORT).show();
                        });
                    } else {
                        downloadMetaModelFinished = true;
                        activity.runOnUiThread(() -> {
                            if (downloadModelFinished && downloadMetaModelFinished) binding.buttonStart.setVisibility(View.VISIBLE);
                        });
                    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java b/app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.java
index 6318270..b5f2433 100755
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
+    static final String model16SHA256 = "5c64ba3ffab264ccbfafe784896392051a86be63b0cc507e7683db7df114546b";
+    static final String model32SHA256 = "55f3e4055b1a13bfa9a2452731d0d34f6a02d6b775a334362665892794165e4c";
+    static final String metaModelSHA256 ="1226f23fc20362617deb09178f366111b70cf085c2c82893f2814e5acedce6c2";
     static long model16Size = 25932528;
     static final long model32Size = 51726412;
     static final long metaModelSize = 14770468;
@@ -45,13 +44,13 @@ public class Downloader {
     public static boolean checkModels(final Activity activity) {
         File modelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + modelFILE);
         File metaModelFile = new File(activity.getDir("filesdir", Context.MODE_PRIVATE) + "/" + metaModelFILE);
-        String calcModelMD5 = "";
-        String calcMetaModelMD5 = "";
+        String calcModelSHA256 = "";
+        String calcMetaModelSHA256 = "";
         if (modelFile.exists()) {
             try {
                 byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
-                byte[] hash = MessageDigest.getInstance("MD5").digest(data);
-                calcModelMD5 = new BigInteger(1, hash).toString(16);
+                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
+                calcModelSHA256 = new BigInteger(1, hash).toString(16);
             } catch (IOException | NoSuchAlgorithmException e) {
                 throw new RuntimeException(e);
             }
@@ -59,17 +58,17 @@ public class Downloader {
         if (metaModelFile.exists()) {
             try {
                 byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
-                byte[] hash = MessageDigest.getInstance("MD5").digest(data);
-                calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
+                byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
+                calcMetaModelSHA256 = new BigInteger(1, hash).toString(16);
             } catch (IOException | NoSuchAlgorithmException e) {
                 throw new RuntimeException(e);
             }
         }
 
-        if (modelFile.exists() && !(calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5))){modelFile.delete(); downloadModelFinished = false;}
-        if (metaModelFile.exists() && (!calcMetaModelMD5.equals(metaModelMD5) && !calcMetaModelMD5.equals(metaModelV1MD5))) {metaModelFile.delete();downloadMetaModelFinished = false;}
+        if (modelFile.exists() && !(calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256))){modelFile.delete(); downloadModelFinished = false;}
+        if (metaModelFile.exists() && !calcMetaModelSHA256.equals(metaModelSHA256)) {metaModelFile.delete();downloadMetaModelFinished = false;}
 
-        return (calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5)) && (calcMetaModelMD5.equals(metaModelMD5) || calcMetaModelMD5.equals(metaModelV1MD5));
+        return (calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256)) && calcMetaModelSHA256.equals(metaModelSHA256);
     }
 
     public static void downloadModels(final Activity activity, ActivityDownloadBinding binding) {
@@ -116,16 +115,16 @@ public class Downloader {
                     outStream.close();
                     inStream.close();
 
-                    String calcModelMD5="";
+                    String calcModelSHA256="";
                     if (modelFile.exists()) {
                         byte[] data = Files.readAllBytes(Paths.get(modelFile.getPath()));
-                        byte[] hash = MessageDigest.getInstance("MD5").digest(data);
-                        calcModelMD5 = new BigInteger(1, hash).toString(16);
+                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
+                        calcModelSHA256 = new BigInteger(1, hash).toString(16);
                     } else {
                         throw new IOException();  //throw exception if there is no modelFile at this point
                     }
 
-                    if (!(calcModelMD5.equals(model16MD5) || calcModelMD5.equals(model32MD5) )){
+                    if (!(calcModelSHA256.equals(model16SHA256) || calcModelSHA256.equals(model32SHA256) )){
                         modelFile.delete();
                         downloadModelFinished = false;
                         activity.runOnUiThread(() -> {
@@ -185,16 +184,16 @@ public class Downloader {
                     outStream.close();
                     inStream.close();
 
-                    String calcMetaModelMD5="";
+                    String calcMetaModelSHA256="";
                     if (metaModelFile.exists()) {
                         byte[] data = Files.readAllBytes(Paths.get(metaModelFile.getPath()));
-                        byte[] hash = MessageDigest.getInstance("MD5").digest(data);
-                        calcMetaModelMD5 = new BigInteger(1, hash).toString(16);
+                        byte[] hash = MessageDigest.getInstance("SHA-256").digest(data);
+                        calcMetaModelSHA256 = new BigInteger(1, hash).toString(16);
                     } else {
                         throw new IOException();  //throw exception if there is no modelFile at this point
                     }
 
-                    if (!calcMetaModelMD5.equals(metaModelMD5)){
+                    if (!calcMetaModelSHA256.equals(metaModelSHA256)){
                         metaModelFile.delete();
                         downloadMetaModelFinished = false;
                         activity.runOnUiThread(() -> {
````
