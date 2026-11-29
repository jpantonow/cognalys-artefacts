Reason: confirmed violation without a safe correction: impact not confirmed

RVSec reported that the salt given to `PBEKeySpec` in `WebAccessUsers.derive` (android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt:121) was not seen coming from a randomized source. I read the whole file and all callers of `derive`; they are all in that file (lines 40, 46, 65, 89, 103).

What the code does:
- Every salt that is stored for an account is made by `random()` (line 119): 24 bytes from `SecureRandom`, turned into a 48-character hex string. `derive` then passes `salt.toByteArray()`, the bytes of that hex text, to `PBEKeySpec`. At its origin the salt is random.
- When the login is made, `derive` receives the salt as a string read back from the `accounts_v2` preference (lines 26-33, 102-103). Neither the hex step nor the storage round trip can be followed back to `SecureRandom.nextBytes` by a runtime checker. This most likely explains the report. I could not tell from the code which call path RVSec saw.
- One salt is a constant: for an unknown login name, `derive(password, "0".repeat(48))` (line 103) runs only to keep response time similar. Its result is never compared, because `user == null` returns 401 first (line 104). Nothing is stored or authenticated with it.
- The other arguments are fine: 210,000 iterations, a `String`-derived `CharArray` password that comes from user input rather than a literal, and `clearPassword()` in `finally`.

Why I am not proposing a change:
- Passing the raw `SecureRandom` array to `PBEKeySpec` would change the bytes that are hashed. Existing stored hashes were computed over the ASCII hex bytes, and `android/test-lifecycle.py:14` builds accounts the same way (`salt.encode()`). Every existing account would stop logging in unless the code added a versioned salt format and re-hashed each account after a successful login.
- Even with that migration, the login path would still read the salt from storage, so the call that RVSec sees at login would still not trace back to `SecureRandom`. The migration would add a second hashing path in authentication code without a clear gain: the stored salts are already 192 bits from `SecureRandom`, as the README describes (README.md:741).
- Replacing the constant dummy salt with `random()` would be harmless, but it would give the checker the same hex-text shape as the other calls. I cannot show that it would change what RVSec reports.

I found no security impact. I did not run the app, so I could not confirm which call RVSec observed. I did not research external documentation for this decision. It rests on the repository code.
