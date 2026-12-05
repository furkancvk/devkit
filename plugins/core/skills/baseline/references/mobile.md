# Mobile apps

iOS and Android, native or cross-platform. The server side is covered by the other lists; the app is never the place where a rule is enforced.

## Security

- Is sensitive data kept only in the platform's secure storage, and kept out of logs, backups, screenshots and the clipboard? [MASVS-STORAGE-1, MASVS-STORAGE-2; M9]
- Is there no key or secret in the app itself? Whatever ships in the binary can be read. [M1; MASVS-CRYPTO-2]
- Is all network traffic encrypted to current standards, with no cleartext exception? [MASVS-NETWORK-1; M5]
- Are sign-in and permission decided on the server, with the app treated as untrusted, and are sensitive operations confirmed again? [MASVS-AUTH-1, MASVS-AUTH-3; M3]
- Is everything that arrives from outside the app (a deep link, another app, a web view, a QR code, a notification) validated as untrusted input? [MASVS-CODE-4, MASVS-PLATFORM-1, MASVS-PLATFORM-2; M4]
- Are deep links verified so that only your domain opens your app? [Android App Links; Apple Universal links]
- Do the libraries and SDKs have no known vulnerabilities, and can an old version of the app be made to update? [MASVS-CODE-3, MASVS-CODE-2; M2]

## Privacy and the stores

- Does the app ask only for the data and permissions its core function needs, say what it collects, and let the user control it? [MASVS-PRIVACY-1, MASVS-PRIVACY-3, MASVS-PRIVACY-4; M6]
- Is a permission requested at the moment it is needed, with the reason, and does the app still work, with less, when it is refused, without asking again and again? [Android Request permissions; ASRG 5.1.1]
- If accounts can be created in the app: can the account be deleted in the app, and on Android also through a web link? [ASRG 5.1.1; Play Account deletion]
- Are digital goods sold through the store's purchase system, is there a privacy policy in the app and the listing, and is the data-safety declaration true? [ASRG 3.1.1, 5.1.1; Play Data safety]
- If a third-party sign-in is offered: is there an equivalent option that shares only name and email? [ASRG 4.8]
- Is it more than a wrapped website, and does the review team get a working build with a demo account? [ASRG 4.2, 2.1]
- Does it target the API level the store currently requires? [Play Target API]

## Behaviour

- Is the local store the source of truth, so reading works offline, with writes queued and retried with growing waits, and a rule for conflicts? [Android Offline-first]
- Does background work go through the platform's scheduler, in pieces that survive being interrupted? [Android Background work]
- Are crashes and freezes measured in production and kept under the store's thresholds (on Android, 1.09% of sessions crashing and 0.47% not responding), with nothing slow on the main thread? [Android Vitals]
- Does the layout handle system bars and cut-outs, both orientations, and the user's own text size? [Android Edge-to-edge; WCAG 1.3.4, 1.4.4]
- Are touch targets at least 44 pt on iOS and 48 dp on Android? Does every swipe, drag, pinch or shake have a single-tap alternative, and does an action fire on release so it can be cancelled? [HIG; M3; WCAG 2.5.1, 2.5.2, 2.5.4, 2.5.7]
- Does every control have a label for the screen reader, with decorative images hidden from it? [Android Accessibility; WCAG 4.1.2]
