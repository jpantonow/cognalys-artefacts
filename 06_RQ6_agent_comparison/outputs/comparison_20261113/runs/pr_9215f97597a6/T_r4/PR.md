# Require RSA keys of at least 2048 bits for enrollment

Remove the 1024-bit option from the enrollment screen and reject key lengths below 2048 bits when generating an enrollment key. This also prevents automatic enrollment from generating weak keys when a smaller length is supplied through managed configuration. Managed configurations using a smaller length must be updated for automatic enrollment to succeed.

The Google debug build passed using the supplied build check.
