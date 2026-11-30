<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Question about the SSLContext use in <init>

**Repository:** `paroj/DSub2000`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `<init>`
- **Class:** `github.paroj.dsub2000.service.RESTMusicService`
- **File:** `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java`
- **Specification:** `SSLContextSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The constructor passes a locally constructed anonymous X509TrustManager as the TrustManager[] argument to SSLContext.init. Its checkClientTrusted and checkServerTrusted methods are empty, and the manager is not TrustManagerFactory-produced. The same insecure connection path also installs an always-accepting hostname verifier.

## Why I have not prepared a pull request

I have not opened a pull request because it would take away what a setting users turn on does.

## Question for the maintainers

Should the setting keep its current effect, or would you accept a safer way to provide it?

## Possible next step

If a migration is desirable, with your answer I can prepare a change that respects it.
