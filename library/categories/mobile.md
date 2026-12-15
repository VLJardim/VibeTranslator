# Mobile apps

Installed phone or tablet apps, gestures, app lifecycle, offline state and device integrations.

## Research

Identify device OS, native or cross-platform runtime, release variant, navigation route and the last action before failure. Map visible labels or deep links through the screen and gesture recognizers to local storage, lifecycle listeners, background tasks or native modules. Check platform-specific implementations and existing simulator tests.

- “It resets when I come back” needs a distinction between navigation remount, background/resume, process death and expired remote data. Compare saved state before pause and restored state on launch. Confirm the affected OS and build when a web preview or simulator passes.
- “It spins on the train” may be missing offline reads, a stuck request, queued writes or retries producing duplicate effects. Trace one logical action through durable storage, acknowledgements and server replay handling. Involve API research for a remote duplicate.
- “The swipe feels sticky” can reflect gesture arbitration, a busy UI thread or animation timing. Compare gesture start, first visual change and frame pacing with scrolling and nested controls.

For a new app ask which device capabilities are essential. Use existing Swift, Kotlin, Flutter or React Native conventions where present. Consider a browser experience if installation is optional.

## Advice

Recommend the smallest lifecycle, gesture or sync change that matches the evidence. Explain what the user sees before remote confirmation, which data persists after closing the app and trade-offs such as stale reads, battery use or conflicting edits. Do not promise background execution on every device. Keep intentional repeat actions distinct from retries.

For offline changes, verify a single action in airplane mode, forced restart, reconnect and a lost acknowledgement with an isolated fake service or test backend. Assert the visible state, pending count and final remote effect, then try a second intentional action. For gestures, replay a short swipe and a competing scroll. Separate simulator results from physical-device unknowns.
