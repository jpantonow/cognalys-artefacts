# Review rotation of location and chat device identifiers

The app derives the device identifier sent with locations and chat messages from the Android ID and a date using SHA-1. Anyone who knows the Android ID can calculate identifiers for other dates; switching to a stronger digest alone would not prevent that linking.

The identifier is calculated when the user model is created, so it can also remain unchanged past the date boundary while the app process stays alive. This may let recipients of location data link activity for longer than intended.

Could we agree on the intended rotation period and server requirements, then use a randomly generated identifier that rotates on schedule? Compatibility with existing clients and the server's handling of identifier changes should be checked as part of that work.
