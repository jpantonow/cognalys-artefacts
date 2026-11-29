# Require at least 2048-bit RSA keys for enrollment

Remove the 1024-bit option and reject enrollment key lengths below 2048 bits before generating a key. This also prevents managed configurations from generating weak RSA keys during automatic enrollment.

Existing managed configurations requesting smaller keys must be updated for automatic enrollment to succeed.

The Google debug build passed with `build_check`.
