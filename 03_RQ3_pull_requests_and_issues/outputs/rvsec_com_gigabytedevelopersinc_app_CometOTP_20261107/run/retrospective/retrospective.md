# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 25% |
| abstentions | 3 | 75% |
| published | 0 | 0% |

Actions taken: `abstain` 3, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/loadOrGenerateAsymmetricKeyPair** ended at `plan`
  - `plan:no complete edit is established that changes the reported initialization while retaining the androidkeystore alias and g` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/0_loadOrGenerateAsymmetricKeyPair_patch_plan.json`
    > No complete edit is established that changes the reported initialization while retaining the AndroidKeyStore alias and generation parameters. The packet identifies no producer that the monitor recogni
  - `plan:passing rsakeygenparameterspec directly or using the integer initialization overload does not supply the androidkeystore` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/0_loadOrGenerateAsymmetricKeyPair_patch_plan.json`
    > Passing RSAKeyGenParameterSpec directly, or using the integer initialization overload, does not supply the AndroidKeyStore alias, purposes, padding and certificate configuration required by this path.
  - `plan:adding rsakeygenparameterspec inside the existing builder would still pass the built keygenparameterspec to the reported` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/0_loadOrGenerateAsymmetricKeyPair_patch_plan.json`
    > Adding RSAKeyGenParameterSpec inside the existing builder would still pass the built KeyGenParameterSpec to the reported call; the packet does not establish that the outer object receives the required
- **com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/loadOrGenerateWrappedKey** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/2_loadOrGenerateWrappedKey_adjudication.json`
    > No violation of the reported provenance requirement is established: the source passes SecureRandom-filled bytes to SecretKeySpec, and the rule accepts randomized material without requiring Key.getEnco
  - `adjudication:no_established_source_violation` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/2_loadOrGenerateWrappedKey_adjudication.json`
    > The reported lack of Key.getEncoded() provenance does not violate the rule when the material is randomized. No source-level defect has been established from which to write a repair.
- **com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/unwrap** ended at `validated`
- **com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/generateSymmetricKey** ended at `plan`
  - `plan:changing generatesymmetrickey to obtain encoded bytes from an existing key requires identifying the reported producer an` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/4_generateSymmetricKey_patch_plan.json`
    > Changing generateSymmetricKey to obtain encoded bytes from an existing Key requires identifying the reported producer and its available value. The target receives only a byte array, and the runtime tr
  - `plan:changing the parameter to accept an existing secretkey would require compatible changes at every caller and potentially` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/4_generateSymmetricKey_patch_plan.json`
    > Changing the parameter to accept an existing SecretKey would require compatible changes at every caller and potentially its typed consumers. Exact source is unavailable for required paths including Ba
  - `plan:generating or deriving replacement key bytes at the target would change the supplied bytes and is not authorized while e` — open `error_solutions/v2_artifacts/com.gigabytedevelopersinc.app.CometOTP.debug_1.apk/4_generateSymmetricKey_patch_plan.json`
    > Generating or deriving replacement key bytes at the target would change the supplied bytes and is not authorized while existing encrypted data and shared-key compatibility are unresolved. [C1, C3]

## New failure signatures

- `adjudication:no_established_source_violation` — 1 run(s)
- `plan:adding rsakeygenparameterspec inside the existing builder would still pass the built keygenparameterspec to the reported` — 1 run(s)
- `plan:changing generatesymmetrickey to obtain encoded bytes from an existing key requires identifying the reported producer an` — 1 run(s)
- `plan:changing the parameter to accept an existing secretkey would require compatible changes at every caller and potentially` — 1 run(s)
- `plan:generating or deriving replacement key bytes at the target would change the supplied bytes and is not authorized while e` — 1 run(s)
- `plan:no complete edit is established that changes the reported initialization while retaining the androidkeystore alias and g` — 1 run(s)
- `plan:passing rsakeygenparameterspec directly or using the integer initialization overload does not supply the androidkeystore` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 25 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 25 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 0 | 2.7 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 7 | 0 | 5.1 | 0 | 0 |
| external_research.research | 8 | 1 | 3.5 | 0 | 0 |
| external_research.synthesis | 8 | 1 | 2.5 | 0 | 0 |
| patch_planning | 3 | 0 | 1.5 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
