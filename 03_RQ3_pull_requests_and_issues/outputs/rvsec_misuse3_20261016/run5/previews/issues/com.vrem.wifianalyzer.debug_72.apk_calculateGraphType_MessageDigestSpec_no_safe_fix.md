<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for MessageDigestSpec finding in calculateGraphType

**Repository:** `VREMSoftwareDevelopment/WifiAnalyzer`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `calculateGraphType`
- **Class:** `com.vrem.wifianalyzer.wifi.graphutils.GraphWrapper`
- **File:** `app/src/main/kotlin/com/vrem/wifianalyzer/wifi/graphutils/GraphWrapper.kt`
- **Specification:** `MessageDigestSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

The reported order predicate is violated because the source's MD5 factory invocation fails the rule's required algorithm predicate and therefore is not a qualifying Get event; the following update(byte[]) and digest() calls have no modeled qualifying Get predecessor. The source also independently violates the algorithm-membership constraint by selecting MD5.

## Why I have not prepared a pull request

I have not opened a pull request yet because TEST_PLACED_IN_UNRELATED_FILE; TEST_PLACED_IN_UNRELATED_FILE; TEST_PLACED_IN_UNRELATED_FILE; EXISTING_TEST_EXPECTATIONS_REWRITTEN; STORED_DERIVED_VALUE_CHANGED; STORED_DERIVED_VALUE_CHANGED; RUNTIME_DISCRIMINATOR_STILL_USES_DIGEST; UNVERIFIED_BEHAVIORAL_MAPPING_LITERAL, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
