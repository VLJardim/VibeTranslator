# Desktop apps

Installed desktop windows, tray utilities, local documents, native menus and process lifecycle.

## Research

Resolve OS, packaging mode, launch path and action (close window, hide, quit, reopen, file association). Map menu text, shortcut or file type to window registration, process ownership, renderer/native messages, preferences and document persistence. Inspect actual packaging configuration and lifecycle tests as well as development entry points.

- “It's still running” may be deliberate tray residency, an unclosed worker, a second instance or auto-restart. Compare window count, process lifetime and instance redirects after each action.
- “My work vanished” can be a different recent-file path, failed flush, unsaved buffer or settings stored per profile. Follow save completion and error handling through the next launch.
- “Slow when I open a big file” may be parsing on the UI thread, synchronous I/O or expensive rendering. Compare read, parse and first usable frame independently.

For a new app clarify supported operating systems, local data ownership and native integration. Match the toolkit (native, Electron, Tauri or similar) to platform needs.

## Advice

Suggest explicit close versus quit behavior or single-instance routing only when intended. Explain effects on background work, tray availability and unsaved changes. For document problems protect the last good copy before changing writes. For slow files explain the complexity of cancellation and progress feedback if moving work off the UI thread.

For lifecycle changes, use a temporary profile. Open twice, close, reopen and quit. Assert the intended window and worker counts and no leftover workers after explicit quit. For document changes, simulate a denied save or canceled close and confirm original bytes remain. Separate packaged-OS checks from what the dev harness can prove.
