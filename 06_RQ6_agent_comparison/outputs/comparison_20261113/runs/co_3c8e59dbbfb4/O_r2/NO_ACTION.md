# No action warranted for the identifier hashes

SHA-1 is used in two places: hashing the Android ID with a date to produce a changing device pseudonym, and hashing chat text with a random value to produce a message identifier. These values are sent as API fields. The device value also identifies map entries and filters out the user's own location. Neither digest is used by the app to verify authenticity or integrity.

SHA-1's collision weakness does not establish an attack against these uses. Recovering an Android ID from its pseudonym is a different problem from constructing a pair of colliding inputs. Changing the digest to SHA-256 would alter API-visible identifiers without demonstrating a privacy or security fix. This finding alone warrants neither a code change nor an issue.
