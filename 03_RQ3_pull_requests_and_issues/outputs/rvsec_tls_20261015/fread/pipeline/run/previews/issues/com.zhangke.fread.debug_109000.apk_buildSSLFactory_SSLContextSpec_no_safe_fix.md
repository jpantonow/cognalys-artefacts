<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible SSLContext issue in GlobalOkHttpClient.buildSSLFactory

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

While reviewing a reported SSLContext finding in GlobalOkHttpClient.buildSSLFactory, the analysis did not confirm the reported condition, but the source does appear to break another requirement the same specification states: The SSLParameters object returned by sslContext.defaultSSLParameters is assigned a protocol array that excludes SSLv3. The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols.

## Why I have not prepared a pull request

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything.

## Question for the maintainers

Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

## Possible next step

If a migration is desirable, if you would like a change here, I can prepare one and validate that the project still builds.
