# SHA-1 device identifiers need a server migration

I traced `AeSimpleSHA1.SHA1` to `MessageDigest.getInstance("SHA-1")`, which RVSec reported. It hashes the Android ID plus a date for device IDs, and chat text plus `Math.random()` for message IDs. [Android recommends SHA-2](https://developer.android.com/privacy-and-security/cryptography#choose-a-recommended-algorithm) when compatibility permits; I haven't established a security impact here.

I didn't open a pull request because changing the shared digest changes existing device keys, and the [published backend](https://raw.githubusercontent.com/criticalmaps/criticalmaps-api/master/sql/save_locations.sql) updates locations by those keys. Accepting both hashes locally cannot merge those records; I couldn't verify whether that backend matches today's endpoints.

Should the server migrate device identifiers before clients switch algorithms? This issue can simply be closed if retaining SHA-1 is intentional. Otherwise I'm happy to update the client and preserve old-data handling once the migration is defined.
