# No action

The runtime report says that `ScepClient.CertReq` called RSA key generation with a key size the provider rejected. I read every path that reaches that call. I did not find a way for normal use of the app to trigger it, so I don't think the maintainers need to hear about it.

How the key size reaches the call:

- In the interactive screen, the size comes from a spinner. Its entries are 1024, 2048, 4096 and 8192 (`rsa_lens` in `strings.xml`). All four are ordinary RSA sizes. The default is 4096.
- In automatic enrollment, `CertInstaller` reads the managed-configuration integer `rsa-key-length`. If it is unset, it uses 4096. The only way to get a rejected size here is for an administrator to configure a nonsensical number, such as 0 or a negative value. In that case the provider throws and the existing `catch (Exception)` in `requestScep` logs the message. The worker does not crash. Rejecting a bad configuration value and logging it is reasonable behaviour.
- In the interactive screen with a managed value, `setSpinnerDefault` only selects a spinner entry that matches the configured value. A value not in the list is ignored, so the spinner never hands an invalid size to the key generator.

The report gives no key size, so I can't tell which value triggered it. The most likely explanation is that the checker drove `CertReq` with a synthetic size, or ran on a device whose provider does not support one of the larger sizes. That would be a limitation of that environment, not something the app's own inputs produce.

I did not change any code. Adding validation would only turn one logged error into another, and a check against a fixed list of sizes could reject valid administrator choices such as 3072. I did not run the app or the build, since there is no code change to verify.
