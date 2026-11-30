# Retrospective: subset_mtgfam_fetch

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `plan`
  - `plan:marketpricefetcher.fetch: substituting randomized iv bytes changes the parameters used to decrypt the existing ciphertex` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/0_fetch_patch_plan.json`
    > MarketPriceFetcher.fetch: substituting randomized IV bytes changes the parameters used to decrypt the existing ciphertexts and cannot establish preservation of the three token-request values [C1, C2, 
  - `plan:marketpricefetcher.fetch: substituting a fresh key changes decryption the packet identifies no platform key containing t` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/0_fetch_patch_plan.json`
    > MarketPriceFetcher.fetch: substituting a fresh key changes decryption; the packet identifies no platform Key containing the original key material whose encoded bytes can supply SecretKeySpec [C2, C7].
  - `plan:marketpricefetcher.fetch and a candidate ciphertext or resource producer: constructing an equivalent replacement require` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/0_fetch_patch_plan.json`
    > MarketPriceFetcher.fetch and a candidate ciphertext or resource producer: constructing an equivalent replacement requires the existing ciphertexts and resource bytes, which the packet does not provide

## New failure signatures

- `plan:marketpricefetcher.fetch and a candidate ciphertext or resource producer: constructing an equivalent replacement require` — 1 run(s)
- `plan:marketpricefetcher.fetch: substituting a fresh key changes decryption the packet identifies no platform key containing t` — 1 run(s)
- `plan:marketpricefetcher.fetch: substituting randomized iv bytes changes the parameters used to decrypt the existing ciphertex` — 1 run(s)

## Verdict changed since an earlier run

- com.gelakinetic.mtgfam_99.apk/fetch: proposed (`validated`, subset_revisao_lacunas) → abstained (`plan`); the evidence it was given also changed.

## Stage history of findings run before

- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication → adjudication → validated → plan

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 1.1 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0.9 | 0 | 0 |
| external_research.research | 2 | 0 | 4.1 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 1.8 | 0 | 0 |
| patch_planning | 1 | 0 | 0.7 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 2.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
