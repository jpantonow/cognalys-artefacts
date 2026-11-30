<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Possible MessageDigest issue in AccessPointsAdapterData.calculateChildType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `calculateChildType`
- **Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`
- **File:** `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterData.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

While reviewing a reported MessageDigest finding in AccessPointsAdapterData.calculateChildType, the analysis did not confirm the reported condition, but the source does appear to break another requirement the same specification states: The digest factory algorithm belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512. The reviewed source calls the imported java.security.MessageDigest.getInstance with the literal "MD5". MD5 is not one of the three algorithms permitted by the verified specification.

## Why I have not prepared a pull request

I have not opened a pull request because this is not the condition that was originally reported, and I would rather check with you before changing anything.

## Question for the maintainers

Does this reflect the intended behaviour, or would you like me to prepare a patch for it?

## Possible next step

If a migration is desirable, if you would like a change here, I can prepare one and validate that the project still builds.
