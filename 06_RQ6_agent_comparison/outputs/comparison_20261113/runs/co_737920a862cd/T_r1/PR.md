# Client certificates: keep hostname selection isolated

## What and why

Use the captured hostname to select a client certificate whenever it is available. If that hostname has no certificate, do not fall back to a certificate saved for the server's IP address. This prevents a connection from presenting another gateway's certificate when both resolve to the same address.

## How I tested it

- Tests added: Updated the host test to cover an unmatched hostname with a certificate saved for the socket's IP address.
- The focused Android host tests passed. The Android debug build passed with a writable Android user directory.
- On a device: Not tested.

## Screenshots

Not applicable.

## Checklist

- [ ] One feature or fix, and its ROADMAP item is ticked
- [ ] Up to date with `master`, and the command under "Tests" in CONTRIBUTING.md passes
- [ ] A late answer after a profile, gateway or chat switch is dropped; reconnect, rotation and a second tap work
- [ ] Anything cached or stored is keyed by gateway and profile
- [ ] Tested with unusual text, if it shows replies or other gateway text: code fences, very long words, CRLF, empty values
- [ ] No tokens in URLs, and no fetches of an address on the user's own network that a reply or page links to
- [ ] Reuses the app's components, fits at 360 dp in both themes, and icon buttons have content descriptions
- [ ] The desktop app builds (`./gradlew :desktopApp:compileKotlinJvm`)
- [ ] "Allow edits by maintainers" is on
