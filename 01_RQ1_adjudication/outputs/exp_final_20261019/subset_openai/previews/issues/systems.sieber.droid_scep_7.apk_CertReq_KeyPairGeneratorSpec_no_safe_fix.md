<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Review requested for KeyPairGeneratorSpec finding in CertReq

**Repository:** `schorschii/Droid_SCEP`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving software analysis. While analyzing this project, I identified a potential issue in the file listed below. Since this finding may depend on the project's context, I wanted to contact you before proposing any changes. Would you be open to me preparing a pull request addressing the method involved? Thank you for your time!

## Analysis context

- **Method:** `CertReq`
- **Class:** `systems.sieber.droid_scep.ScepClient`
- **File:** `app/src/main/java/systems/sieber/droid_scep/ScepClient.java`
- **Specification:** `KeyPairGeneratorSpec`
- **Analysis tool:** `RVSec`

## What the analysis found

CertReq passes the unconstrained isKeyLen parameter directly to RSA KeyPairGenerator.initialize(int), without a preceding allowlist guard. This permits values outside the required {3072, 4096} set; 8192 was observed at that call.

## Why I have not prepared a pull request

I have not opened a pull request yet because REJECTS_CALLER_SUPPLIED_VALUE, so I could not validate a generated patch automatically this time.

## Question for the maintainers

Could you help clarify the unresolved scope or compatibility assumptions above so I can prepare a safe patch?

## Possible next step

If a migration is desirable, once that is resolved, I can rerun the analysis and prepare a validated patch for review.
