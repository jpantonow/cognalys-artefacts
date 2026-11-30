<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Validate RSA key sizes before enrollment

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `9215f97597a6` |
| Solution revision | `1ff20f6ba2` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `553c56c81e8d13a2f768ef5bbc195c5d5fa6fdc7` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 9215f97597a6
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `ScepClient.CertReq` in `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`.

I found that enrollment passed the configured RSA key size directly to `KeyPairGenerator.initialize(int)`. A measured 8192-bit value reached that call, even though the analysis tool’s RSA rule permits 3072 and 4096.

I added a shared RSA key-size check before key generation and applied it to the enrollment UI, saved settings, spinner choices, and application restrictions. Unsupported or malformed values are reported and cannot start enrollment; permitted values are preserved unchanged. The provider-neutral RSA generator flow remains unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleGoogleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/systems/sieber/droid_scep/ScepClient.java` — `ScepClient.verifyRsaKeySize`

````java
    public static class CertReqResponse {
        CertStore mCertStore;
        PrivateKey mPrivKey;
        public CertReqResponse(CertStore certStore, PrivateKey privKey) {
            mCertStore = certStore;
            mPrivKey = privKey;
        }
    }

    public static int verifyRsaKeySize(int keySize) {
        if(keySize != 3072 && keySize != 4096) {
            throw new IllegalArgumentException("Unsupported RSA key size: " + keySize);
        }
        return keySize;
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepClient.java` — `ScepClient.CertReq`

````java
        // generate key
        KeyPairGenerator keyGen = KeyPairGenerator.getInstance("RSA");
        int verifiedKeyLength = verifyRsaKeySize(isKeyLen);
        keyGen.initialize(verifiedKeyLength);
        KeyPair keyPair = keyGen.genKeyPair();
````

#### `app/src/main/java/systems/sieber/droid_scep/CertInstaller.java` — `CertInstaller.doWork()`

````java
    @Override
    public Result doWork() {
        if(Build.VERSION.SDK_INT < Build.VERSION_CODES.LOLLIPOP) {
            Log.w(TAG, "Auto enrollment is only supported on API level 21 or higher.");
            return Result.failure();
        }

        Context c = getApplicationContext();
        RestrictionsManager restrictionsMgr = (RestrictionsManager) c.getSystemService(Context.RESTRICTIONS_SERVICE);
        Bundle appRestrictions = restrictionsMgr.getApplicationRestrictions();
        int renewDays = appRestrictions.getInt("renew-days", Integer.parseInt(c.getString(R.string.default_renew_days)));
        String url = appRestrictions.getString("scep-url");
        String alias = appRestrictions.getString("keystore-alias");
        String caFingerprint = appRestrictions.getString("ca-fingerprint");
        String subjectDn = appRestrictions.getString("subject-dn");
        String upn = appRestrictions.getString("upn");
        String enrollmentChallenge = appRestrictions.getString("enrollment-challenge", "");
        String enrollmentProfile = appRestrictions.getString("enrollment-profile", "");
        int rsaKeyLenInt = appRestrictions.getInt("rsa-key-length", Integer.parseInt(c.getString(R.string.default_rsa_len)));

        if(!appRestrictions.getBoolean("auto-enroll", false)
                || url == null || url.isEmpty()
                || subjectDn == null || subjectDn.isEmpty()
                || alias == null || alias.isEmpty()) {
            Log.i(TAG, "No auto enroll: disabled or config missing");
            return Result.success();
        }

        try {
            ScepClient.verifyRsaKeySize(rsaKeyLenInt);
        } catch(IllegalArgumentException e) {
            Log.e(TAG, "Unsupported RSA key length configured: " + rsaKeyLenInt);
            return Result.failure();
        }

        Log.d(TAG, "Starting work...");
        mPolicyManager = (DevicePolicyManager) c.getSystemService(Context.DEVICE_POLICY_SERVICE);
        // mPolicyManager.hasKeyPair(alias) requires API level 31...
        X509Certificate[] chain = null;
        try {
            chain = KeyChain.getCertificateChain(c, alias);
        } catch(KeyChainException | InterruptedException e) {
            Log.d(TAG, e.getMessage());
            //return Result.failure();
        }
        if(chain != null && chain.length > 0 && renewDays > 0) {
            // check if existing cert needs renewal
            long expiresInDays = TimeUnit.DAYS.convert(chain[0].getNotAfter().getTime() - (new Date()).getTime(), TimeUnit.MILLISECONDS);
            if(expiresInDays < renewDays) {
                // request or poll new cert
                requestScep(url, subjectDn, upn, enrollmentChallenge, caFingerprint, enrollmentProfile, rsaKeyLenInt, alias);
            } else {
                Log.i(TAG, alias+" expires on "+chain[0].getNotAfter().toString());
            }
        } else {
            // request or poll new cert
            requestScep(url, subjectDn, upn, enrollmentChallenge, caFingerprint, enrollmentProfile, rsaKeyLenInt, alias);
        }

        // indicate whether the work finished successfully with the Result
        return Result.success();
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment imports`

````java
import java.io.OutputStream;
import java.util.ArrayList;
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.unsupportedRsaKeySize`

````java
    Spinner spinnerKeyLen;
    String keystoreAlias;
    private String unsupportedRsaKeySize;
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.onViewCreated RSA key-size configuration`

````java
            // apply MDM policies
            applyPolicies();
            restrictRsaKeySizeSpinner();
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.onPause`

````java
    @Override
    public void onPause() {
        super.onPause();

        // save settings
        SharedPreferences.Editor edit = sharedPrefSettings.edit();
        edit.putString("scep-url", editTextUrl.getText().toString());
        edit.putBoolean("save-to-file", radioButtonSaveToFile.isChecked());
        edit.putString("subject-dn", editTextCommonName.getText().toString());
        edit.putString("upn", editTextUpn.getText().toString());
        edit.putString("enrollment-challenge", editTextEnrollmentChallenge.getText().toString());
        edit.putString("enrollment-profile", editTextEnrollmentProfile.getText().toString());
        try {
            int selectedKeySize = ScepClient.verifyRsaKeySize(
                    Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()))
            );
            edit.putInt("rsa-key-length", selectedKeySize);
        } catch(IllegalArgumentException e) {
            CommonDialog.show(activity, e.getClass().getName(), "Unsupported RSA key size", CommonDialog.Icon.ERROR, false);
        }
        edit.apply();
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.setSpinnerDefault and RSA key-size filtering adapter`

````java
    private void setSpinnerDefault(Spinner s, String def) {
        try {
            ScepClient.verifyRsaKeySize(Integer.parseInt(def));
        } catch(IllegalArgumentException e) {
            unsupportedRsaKeySize = def;
            return;
        }

        SpinnerAdapter adapter = s.getAdapter();
        for(int i = 0; i < adapter.getCount(); i++) {
            if(adapter.getItem(i).toString().equals(def)) {
                s.setSelection(i);
            }
        }
    }

    private void restrictRsaKeySizeSpinner() {
        SpinnerAdapter adapter = spinnerKeyLen.getAdapter();
        if(adapter == null) {
            spinnerKeyLen.setEnabled(false);
            buttonRequest.setEnabled(false);
            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "No supported RSA key sizes are available", CommonDialog.Icon.ERROR, false);
            return;
        }

        Object selectedItem = spinnerKeyLen.getSelectedItem();
        String selectedKeySize = selectedItem == null ? null : selectedItem.toString();
        boolean selectedKeySizeSupported = false;
        if(selectedKeySize != null) {
            try {
                ScepClient.verifyRsaKeySize(Integer.parseInt(selectedKeySize));
                selectedKeySizeSupported = true;
            } catch(IllegalArgumentException e) {
                if(unsupportedRsaKeySize == null) {
                    unsupportedRsaKeySize = selectedKeySize;
                }
            }
        }

        ArrayList<Integer> permittedPositions = new ArrayList<>();
        for(int i = 0; i < adapter.getCount(); i++) {
            Object item = adapter.getItem(i);
            if(item == null) continue;
            try {
                ScepClient.verifyRsaKeySize(Integer.parseInt(item.toString()));
                permittedPositions.add(i);
            } catch(IllegalArgumentException e) {
                // Unsupported entries must not remain selectable.
            }
        }

        if(permittedPositions.isEmpty()) {
            spinnerKeyLen.setEnabled(false);
            buttonRequest.setEnabled(false);
            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "No supported RSA key sizes are available", CommonDialog.Icon.ERROR, false);
            return;
        }

        spinnerKeyLen.setAdapter(new PermittedRsaKeySizeAdapter(adapter, permittedPositions));
        if(selectedKeySizeSupported) {
            setSpinnerDefault(spinnerKeyLen, selectedKeySize);
        }
        if(unsupportedRsaKeySize != null) {
            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "Unsupported RSA key size: " + unsupportedRsaKeySize, CommonDialog.Icon.ERROR, false);
        }
    }

    private static class PermittedRsaKeySizeAdapter implements SpinnerAdapter {
        private final SpinnerAdapter adapter;
        private final ArrayList<Integer> permittedPositions;

        PermittedRsaKeySizeAdapter(SpinnerAdapter adapter, ArrayList<Integer> permittedPositions) {
            this.adapter = adapter;
            this.permittedPositions = permittedPositions;
        }

        @Override
        public int getCount() {
            return permittedPositions.size();
        }

        @Override
        public Object getItem(int position) {
            return adapter.getItem(permittedPositions.get(position));
        }

        @Override
        public long getItemId(int position) {
            return adapter.getItemId(permittedPositions.get(position));
        }

        @Override
        public boolean hasStableIds() {
            return adapter.hasStableIds();
        }

        @Override
        public View getView(int position, View convertView, ViewGroup parent) {
            return adapter.getView(permittedPositions.get(position), convertView, parent);
        }

        @Override
        public View getDropDownView(int position, View convertView, ViewGroup parent) {
            return adapter.getDropDownView(permittedPositions.get(position), convertView, parent);
        }

        @Override
        public void registerDataSetObserver(android.database.DataSetObserver observer) {
            adapter.registerDataSetObserver(observer);
        }

        @Override
        public void unregisterDataSetObserver(android.database.DataSetObserver observer) {
            adapter.unregisterDataSetObserver(observer);
        }

        @Override
        public int getItemViewType(int position) {
            return adapter.getItemViewType(permittedPositions.get(position));
        }

        @Override
        public int getViewTypeCount() {
            return adapter.getViewTypeCount();
        }

        @Override
        public boolean isEmpty() {
            return permittedPositions.isEmpty();
        }

        @Override
        public boolean areAllItemsEnabled() {
            return adapter.areAllItemsEnabled();
        }

        @Override
        public boolean isEnabled(int position) {
            return adapter.isEnabled(permittedPositions.get(position));
        }
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `ScepFragment.request`

````java
    private void request() {
        final int isKeyLen;
        try {
            isKeyLen = ScepClient.verifyRsaKeySize(
                    Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()))
            );
        } catch(IllegalArgumentException e) {
            CommonDialog.show(activity, e.getClass().getName(), "Unsupported RSA key size", CommonDialog.Icon.ERROR, false);
            return;
        }

        buttonRequest.setEnabled(false);
        buttonRequest.setText(getString(R.string.please_wait));

        CharSequence sURI = editTextUrl.getText();

        // enable some policies
        StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
        StrictMode.setThreadPolicy(policy);

        AsyncTask.execute(new Runnable() {
            @Override
            public void run() {
                try {
                    ScepClient.CertReqResponse r = ScepClient.CertReq(
                            sURI.toString(),
                            editTextCommonName.getText().toString(),
                            editTextUpn.getText().toString(),
                            editTextEnrollmentChallenge.getText().toString(),
                            editTextCaFingerprint.getText().toString().replace(" ", "").trim(),
                            editTextEnrollmentProfile.getText().toString(),
                            isKeyLen
                    );
                    byte[] keystore = ScepClient.certResponse2pkcs12(
                            r.mCertStore, r.mPrivKey,
                            keystoreAlias, editTextKeystorePassword.getText().toString()
                    );

                    // import into system/user keystore
                    activity.runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            installCert(keystore, keystoreAlias);
                        }
                    });

                } catch(ScepClient.RequestPendingException e) {
                    SharedPreferences.Editor editor = sharedPrefTemp.edit();
                    editor.putString("cert", e.getCertPem());
                    editor.putString("key", e.getKeyPem());
                    editor.putString("tid", e.getTransactionId());
                    editor.apply();
                    activity.runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            CommonDialog.show(activity, e.getClass().getName(), getString(R.string.request_pending_help), CommonDialog.Icon.WARN, false);
                            editTextTransactionId.setText(e.getTransactionId());
                        }
                    });

                } catch(ScepClient.BadRequestException e) {
                    e.printStackTrace();
                    activity.runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            CommonDialog.show(activity, e.getClass().getName(), getString(R.string.bad_request_help), CommonDialog.Icon.ERROR, false);
                        }
                    });

                } catch(Exception e) {
                    e.printStackTrace();
                    activity.runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            CommonDialog.show(activity, e.getClass().getName(), e.getMessage(), CommonDialog.Icon.ERROR, false);
                        }
                    });

                } finally {
                    activity.runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            buttonRequest.setEnabled(true);
                            buttonRequest.setText(getString(R.string.request));
                        }
                    });
                }
            }
        });
    }
````

#### `app/src/main/java/systems/sieber/droid_scep/ScepFragment.java` — `PermittedRsaKeySizeAdapter`

````java

````

### Unified diff

````diff
diff --git a/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java b/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
index 9185891..5934493 100644
--- a/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
+++ b/app/src/main/java/systems/sieber/droid_scep/CertInstaller.java
@@ -65,6 +65,13 @@ public class CertInstaller extends Worker {
             return Result.success();
         }
 
+        try {
+            ScepClient.verifyRsaKeySize(rsaKeyLenInt);
+        } catch(IllegalArgumentException e) {
+            Log.e(TAG, "Unsupported RSA key length configured: " + rsaKeyLenInt);
+            return Result.failure();
+        }
+
         Log.d(TAG, "Starting work...");
         mPolicyManager = (DevicePolicyManager) c.getSystemService(Context.DEVICE_POLICY_SERVICE);
         // mPolicyManager.hasKeyPair(alias) requires API level 31...
diff --git a/app/src/main/java/systems/sieber/droid_scep/ScepClient.java b/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
index 6fd8382..53bd50a 100644
--- a/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
+++ b/app/src/main/java/systems/sieber/droid_scep/ScepClient.java
@@ -100,6 +100,13 @@ public class ScepClient {
         }
     }
 
+    public static int verifyRsaKeySize(int keySize) {
+        if(keySize != 3072 && keySize != 4096) {
+            throw new IllegalArgumentException("Unsupported RSA key size: " + keySize);
+        }
+        return keySize;
+    }
+
     public static CertReqResponse CertReq(String enrollmentURL, String entityName, String upn, String enrollmentChallenge, String caFingerprint, String enrollmentProfile, int isKeyLen)
             throws BadRequestException, RequestPendingException, ClientException, TransactionException, NoSuchAlgorithmException, OperatorCreationException, CertificateException, IOException {
 
@@ -122,7 +129,8 @@ public class ScepClient {
 
         // generate key
         KeyPairGenerator keyGen = KeyPairGenerator.getInstance("RSA");
-        keyGen.initialize(isKeyLen);
+        int verifiedKeyLength = verifyRsaKeySize(isKeyLen);
+        keyGen.initialize(verifiedKeyLength);
         KeyPair keyPair = keyGen.genKeyPair();
 
         // create a self signed cert to sign the PKCS7 envelope
diff --git a/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java b/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
index ce59b64..ebbc766 100644
--- a/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
+++ b/app/src/main/java/systems/sieber/droid_scep/ScepFragment.java
@@ -32,6 +32,7 @@ import android.widget.Spinner;
 import android.widget.SpinnerAdapter;
 
 import java.io.OutputStream;
+import java.util.ArrayList;
 
 
 public class ScepFragment extends Fragment {
@@ -52,6 +53,7 @@ public class ScepFragment extends Fragment {
     EditText editTextTransactionId;
     Spinner spinnerKeyLen;
     String keystoreAlias;
+    private String unsupportedRsaKeySize;
 
     SharedPreferences sharedPrefTemp;
     SharedPreferences sharedPrefSettings;
@@ -106,6 +108,7 @@ public class ScepFragment extends Fragment {
 
             // apply MDM policies
             applyPolicies();
+            restrictRsaKeySizeSpinner();
         }
 
         // init buttons
@@ -230,7 +233,14 @@ public class ScepFragment extends Fragment {
         edit.putString("upn", editTextUpn.getText().toString());
         edit.putString("enrollment-challenge", editTextEnrollmentChallenge.getText().toString());
         edit.putString("enrollment-profile", editTextEnrollmentProfile.getText().toString());
-        edit.putInt("rsa-key-length", Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem())));
+        try {
+            int selectedKeySize = ScepClient.verifyRsaKeySize(
+                    Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()))
+            );
+            edit.putInt("rsa-key-length", selectedKeySize);
+        } catch(IllegalArgumentException e) {
+            CommonDialog.show(activity, e.getClass().getName(), "Unsupported RSA key size", CommonDialog.Icon.ERROR, false);
+        }
         edit.apply();
     }
 
@@ -302,6 +312,13 @@ public class ScepFragment extends Fragment {
     }
 
     private void setSpinnerDefault(Spinner s, String def) {
+        try {
+            ScepClient.verifyRsaKeySize(Integer.parseInt(def));
+        } catch(IllegalArgumentException e) {
+            unsupportedRsaKeySize = def;
+            return;
+        }
+
         SpinnerAdapter adapter = s.getAdapter();
         for(int i = 0; i < adapter.getCount(); i++) {
             if(adapter.getItem(i).toString().equals(def)) {
@@ -310,12 +327,138 @@ public class ScepFragment extends Fragment {
         }
     }
 
+    private void restrictRsaKeySizeSpinner() {
+        SpinnerAdapter adapter = spinnerKeyLen.getAdapter();
+        if(adapter == null) {
+            spinnerKeyLen.setEnabled(false);
+            buttonRequest.setEnabled(false);
+            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "No supported RSA key sizes are available", CommonDialog.Icon.ERROR, false);
+            return;
+        }
+
+        Object selectedItem = spinnerKeyLen.getSelectedItem();
+        String selectedKeySize = selectedItem == null ? null : selectedItem.toString();
+        boolean selectedKeySizeSupported = false;
+        if(selectedKeySize != null) {
+            try {
+                ScepClient.verifyRsaKeySize(Integer.parseInt(selectedKeySize));
+                selectedKeySizeSupported = true;
+            } catch(IllegalArgumentException e) {
+                if(unsupportedRsaKeySize == null) {
+                    unsupportedRsaKeySize = selectedKeySize;
+                }
+            }
+        }
+
+        ArrayList<Integer> permittedPositions = new ArrayList<>();
+        for(int i = 0; i < adapter.getCount(); i++) {
+            Object item = adapter.getItem(i);
+            if(item == null) continue;
+            try {
+                ScepClient.verifyRsaKeySize(Integer.parseInt(item.toString()));
+                permittedPositions.add(i);
+            } catch(IllegalArgumentException e) {
+                // Unsupported entries must not remain selectable.
+            }
+        }
+
+        if(permittedPositions.isEmpty()) {
+            spinnerKeyLen.setEnabled(false);
+            buttonRequest.setEnabled(false);
+            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "No supported RSA key sizes are available", CommonDialog.Icon.ERROR, false);
+            return;
+        }
+
+        spinnerKeyLen.setAdapter(new PermittedRsaKeySizeAdapter(adapter, permittedPositions));
+        if(selectedKeySizeSupported) {
+            setSpinnerDefault(spinnerKeyLen, selectedKeySize);
+        }
+        if(unsupportedRsaKeySize != null) {
+            CommonDialog.show(activity, IllegalArgumentException.class.getName(), "Unsupported RSA key size: " + unsupportedRsaKeySize, CommonDialog.Icon.ERROR, false);
+        }
+    }
+
+    private static class PermittedRsaKeySizeAdapter implements SpinnerAdapter {
+        private final SpinnerAdapter adapter;
+        private final ArrayList<Integer> permittedPositions;
+
+        PermittedRsaKeySizeAdapter(SpinnerAdapter adapter, ArrayList<Integer> permittedPositions) {
+            this.adapter = adapter;
+            this.permittedPositions = permittedPositions;
+        }
+
+        @Override
+        public int getCount() {
+            return permittedPositions.size();
+        }
+
+        @Override
+        public Object getItem(int position) {
+            return adapter.getItem(permittedPositions.get(position));
+        }
+
+        @Override
+        public long getItemId(int position) {
+            return adapter.getItemId(permittedPositions.get(position));
+        }
+
+        @Override
+        public boolean hasStableIds() {
+            return adapter.hasStableIds();
+        }
+
+        @Override
+        public View getView(int position, View convertView, ViewGroup parent) {
+            return adapter.getView(permittedPositions.get(position), convertView, parent);
+        }
+
+        @Override
+        public View getDropDownView(int position, View convertView, ViewGroup parent) {
+            return adapter.getDropDownView(permittedPositions.get(position), convertView, parent);
+        }
+
+        @Override
+        public void registerDataSetObserver(android.database.DataSetObserver observer) {
+            adapter.registerDataSetObserver(observer);
+        }
+
+        @Override
+        public void unregisterDataSetObserver(android.database.DataSetObserver observer) {
+            adapter.unregisterDataSetObserver(observer);
+        }
+
+        @Override
+        public int getItemViewType(int position) {
+            return adapter.getItemViewType(permittedPositions.get(position));
+        }
+
+        @Override
+        public int getViewTypeCount() {
+            return adapter.getViewTypeCount();
+        }
+
+        @Override
+        public boolean isEmpty() {
+            return permittedPositions.isEmpty();
+        }
+
+    }
+
     private void request() {
+        final int isKeyLen;
+        try {
+            isKeyLen = ScepClient.verifyRsaKeySize(
+                    Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()))
+            );
+        } catch(IllegalArgumentException e) {
+            CommonDialog.show(activity, e.getClass().getName(), "Unsupported RSA key size", CommonDialog.Icon.ERROR, false);
+            return;
+        }
+
         buttonRequest.setEnabled(false);
         buttonRequest.setText(getString(R.string.please_wait));
 
         CharSequence sURI = editTextUrl.getText();
-        int isKeyLen = Integer.parseInt(String.valueOf(spinnerKeyLen.getSelectedItem()));
 
         // enable some policies
         StrictMode.ThreadPolicy policy = new StrictMode.ThreadPolicy.Builder().permitAll().build();
````
