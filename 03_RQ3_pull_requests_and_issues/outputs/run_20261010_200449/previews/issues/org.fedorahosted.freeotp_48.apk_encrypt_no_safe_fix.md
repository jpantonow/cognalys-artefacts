<!-- PREVIEW ONLY: this Issue has not been published to GitHub. -->

# Clarify CrySL key-provenance modeling for EncryptedKey.encrypt

**Repository:** `freeotp/freeotp-android`  
**Type:** Issue

---

Hi! I'm an undergraduate Computer Engineering student at the University of Brasília (UnB), currently working on a research project involving static analysis of Android apps.

While analyzing this project, I identified a potential issue related to the code described below.

## Analysis context

- **Method:** `encrypt`
- **Class:** `org.fedorahosted.freeotp.encryptor.EncryptedKey`
- **File:** `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java`
- **Specification:** `CipherSpec`
- **Analysis tool:** `ares`

## What the analysis found

The static-rule violation is confirmed: EncryptedKey.encrypt passes a key to Cipher.init(Cipher.ENCRYPT_MODE, key), and the analyzed key lacks a provenance predicate admitted by CipherSpec. The available evidence does not establish the key's concrete producer, lifecycle mechanism, or whether the appropriate resolution is analyzer-policy modeling or a production-code change.

## Why I have not prepared a pull request

No safe PR is ready because the active CrySL predicate-producer rules and dataflow configuration are unavailable. Without them, a source change cannot be shown to satisfy the reported provenance condition, and changing key creation or lifecycle could affect decryption of existing serialized EncryptedKey backup records.

## Question for the maintainers

Which active CrySL predicate-producer rule or dataflow configuration is intended to recognize the key passed to Cipher.init(Cipher.ENCRYPT_MODE, key) in EncryptedKey.encrypt as satisfying CipherSpec's required generatedKey/generatedPubkey/generatedPrivkey provenance predicate?

## Possible next step

If a migration is desirable, identify the active CrySL rules/configuration that produced the alert and confirm the intended producer model for this key. Then validate the selected approach against that analyzer configuration and, if key handling changes, verify compatibility with existing encrypted backup records.
