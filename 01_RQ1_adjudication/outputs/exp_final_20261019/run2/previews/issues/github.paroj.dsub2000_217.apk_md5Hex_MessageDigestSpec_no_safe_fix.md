<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify compatibility requirements before replacing MD5 in Util.md5Hex

**Repository:** `paroj/DSub2000`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `md5Hex`
- **Class:** `github.paroj.dsub2000.util.Util`
- **File:** `app/src/main/java/github/paroj/dsub2000/util/Util.java`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

Util.md5Hex passes the literal `MD5` to `java.security.MessageDigest.getInstance`, which is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512. The available status does not establish a specific runtime security impact.

## Why I have not prepared a pull request

No safe replacement is established. The digest output is used in persisted image-file names, so changing it could make files created by earlier releases undiscoverable without a defined migration or compatibility behavior. The same output is also sent as the REST `t` query parameter, and the server's required digest algorithm and output format are unresolved.

## Question for the maintainers

Can you confirm whether the MD5 output from Util.md5Hex must remain unchanged for both persisted image-file names and the REST `t` parameter, and, if not, specify the supported migration and server-compatibility contract for changing it?

## Possible next step

If a migration is desirable, establish the compatibility contract for existing image-file names and the REST `t` parameter. Once that contract identifies whether MD5 output must be preserved or defines an approved migration and server-compatible replacement, prepare and validate a targeted change.
