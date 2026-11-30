# Retrospective: run_20260915_124127

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 1 |

## Where each finding stopped

- **app-universal-release.apk/verifyChannelPassword** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/app-universal-release.apk/1_verifyChannelPassword_adjudication.json`
    > No source-level cause exists for the reported ChannelPasswordSpec violation: the rule governs com.roman.zemzeme.ui.ChannelPassword, while the reviewed declaration is ChannelManager.verifyChannelPasswo
  - `adjudication:reported-rule applicability is unconfirmed` — open `error_solutions/v2_artifacts/app-universal-release.apk/1_verifyChannelPassword_adjudication.json`
    > The reported ChannelPasswordSpec governs ChannelPassword, but the reviewed source declares ChannelManager. The supplied rule patterns identify verifyChannelPassword by name/signature without establish
  - `adjudication:safe remediation predicate is unavailable` — open `error_solutions/v2_artifacts/app-universal-release.apk/1_verifyChannelPassword_adjudication.json`
    > Independently of the rule overmatch, the source shows a local verifier that always accepts, but it does not establish the credential source or validation predicate that a replacement must implement. R
- **com.ivanovsky.passnotes_11700.apk/createHttpClient** ended at `published`
- **org.ligi.passandroid_373.apk/processFile** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/org.ligi.passandroid_373.apk/2_processFile_adjudication.json`
    > JSON metadata fields (`manifest.json` `pass.json` or `main.json` `id`) can become the child component of `File(spec.targetPath, uuid)`, which is then used for recursive deletion and rename attempts wi
  - `adjudication:unconfirmed reported-condition applicability` — open `error_solutions/v2_artifacts/org.ligi.passandroid_373.apk/2_processFile_adjudication.json`
    > The source proves the metadata-to-filesystem-destination flow and absence of a containment check, but does not establish that an attacker can control the relevant archive metadata. The reported violat
  - `adjudication:unverified governing specification` — open `error_solutions/v2_artifacts/org.ligi.passandroid_373.apk/2_processFile_adjudication.json`
    > No authoritative PathTraversalSpec/rule evidence establishes the governed API, required normalization or resolution semantics, and precise containment requirement. A source recheck can confirm an adde

## New failure signatures

- `adjudication:cause_inferred` — 1 run(s)
- `adjudication:reported-rule applicability is unconfirmed` — 1 run(s)
- `adjudication:safe remediation predicate is unavailable` — 1 run(s)
- `adjudication:unconfirmed reported-condition applicability` — 1 run(s)
- `adjudication:unverified governing specification` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 2 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 2 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 2.6 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 1.3 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.5 | 0 | 0 |
| external_research.research | 2 | 0 | 2.0 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 0.9 | 0 | 0 |
| patch_planning | 1 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
