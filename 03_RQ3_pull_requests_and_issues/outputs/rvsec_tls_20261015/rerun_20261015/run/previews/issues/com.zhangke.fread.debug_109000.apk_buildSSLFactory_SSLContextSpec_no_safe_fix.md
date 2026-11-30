<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for SSLContextSpec finding in buildSSLFactory

**Repository:** `0xZhangKe/Fread`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `buildSSLFactory`
- **Class:** `com.zhangke.framework.architect.http.GlobalOkHttpClient`
- **File:** `framework/src/androidMain/kotlin/com/zhangke/framework/architect/http/GlobalOkHttpClient.kt`
- **Specification:** `SSLContextSpec`
- **Analysis tool:** `ape:sata`

## What the analysis found

The javax.net.ssl.SSLContext call in buildSSLFactory uses the literal "SSL", which violates the verified SSLContextSpec constraint requiring the getInstance protocol argument to be exactly "TLSv1.2" or "TLSv1.3".

## Why I have not prepared a pull request

I have not opened a pull request yet because NAME_CONTRADICTS_BEHAVIOR, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
