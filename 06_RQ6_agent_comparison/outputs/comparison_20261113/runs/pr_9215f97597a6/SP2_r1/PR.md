# Replace the 1024-bit RSA option with 3072 in the key size list

`ScepClient.CertReq` calls `KeyPairGenerator.getInstance("RSA")` and `initialize(isKeyLen)`, where the size comes straight from the key size spinner (`rsa_lens` in `strings.xml`) or from the MDM `rsa-key-length` setting. RVSec reported that the size reaching this call was not one it accepts for RSA (it accepts 3072 and 4096). The default (4096) is fine, but the list also offered 1024-bit keys, which are no longer considered safe for RSA.

This replaces the 1024 entry with 3072 and keeps the list sorted (2048, 3072, 4096, 8192). `ScepClient` itself is unchanged. A saved or MDM-pushed 1024 no longer matches a spinner entry, so the manual screen falls back to the first entry (2048). The automatic enrollment in `CertInstaller` still passes the MDM value to `CertReq` unchanged.

The project builds with this change (`build_check` passed). I haven't tested it on a device, and there is no unit-test source set.

Open point: 2048 and 8192 are still selectable and RVSec would likely still report them if chosen. I left them because they are not weak and some SCEP servers may expect 2048. Whether to drop them, or to clamp MDM-supplied values in `CertReq`, is your call.
