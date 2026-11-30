<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for SSLContextSpec finding in getUnsafeOkHttpClient

**Repository:** `zfdang/zSMTH-Android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `getUnsafeOkHttpClient`
- **Class:** `com.zfdang.zsmth_android.newsmth.SMTHHelper`
- **File:** `app/src/main/java/com/zfdang/zsmth_android/newsmth/SMTHHelper.java`
- **Specification:** `SSLContextSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The reported constraint violation is caused by the governed javax.net.ssl.SSLContext.getInstance call using the literal "SSL", whereas the verified SSLContextSpec Get constraint permits only "TLSv1.2" or "TLSv1.3" (CLAIM-001, CLAIM-002).

## Why I have not prepared a pull request

I have not opened a pull request yet because unsupported source path: app/src/main/res/raw/tls_root_isrg_root_x1.pem, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
