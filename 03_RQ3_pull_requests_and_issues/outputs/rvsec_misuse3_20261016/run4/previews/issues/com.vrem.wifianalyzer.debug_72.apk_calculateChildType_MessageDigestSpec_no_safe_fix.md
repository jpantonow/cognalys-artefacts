<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in calculateChildType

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

The reported order violation is confirmed because MessageDigest.getInstance("MD5") does not satisfy the rule's constrained Get event; therefore the later update(byte[]) and digest() calls are not preceded by an accepted Get event. The underlying source-level predicate also violates the separate algorithm constraint because MD5 is outside the allow-list.

## Why I have not prepared a pull request

I have not opened a pull request yet because the finalized evidence does not authorize a safe patch, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
