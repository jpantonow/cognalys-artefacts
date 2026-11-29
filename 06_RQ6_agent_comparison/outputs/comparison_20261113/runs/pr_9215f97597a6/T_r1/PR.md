# Require RSA keys of at least 2048 bits

Remove the 1024-bit key size from the enrollment screen and reject RSA key sizes below 2048 bits before generating a key. This prevents enrollment from creating weak keys, including when automatic enrollment receives a smaller size through managed configuration. Administrators using a smaller configured size will need to update it for automatic enrollment to succeed.

The Google debug build passes using the supplied build check.
