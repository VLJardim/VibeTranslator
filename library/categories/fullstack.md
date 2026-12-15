# Full-stack web

Web apps with shared records, accounts, multi-user workflows or client and server state.

## Research

Map the user's page, account role, workspace and action to route, component, client query key, request handler, record identity and persistence layer. Follow data back to the screen through any cache or subscription. Check loaders, migrations, tests and existing membership rules. Use synthetic identities in proposed checks.

- “My teammate can't see it” could mean a local-only draft, wrong workspace, rejected write, unsent subscription event or stale cached list. Distinguish in-app navigation, browser focus and hard reload. Compare a separate teammate session with the authoritative record.
- “It keeps coming back” may be an optimistic update rolled back on rejection or a later fetch overwriting a newer edit. Compare request order, server acknowledgement and record revision.
- “It logged me out” might instead be a protected page redirect or stale app state. Compare navigation and signed-in UI state before changing account behavior.

For a new shared app determine who owns each record, who may change it, whether refresh suffices and whether the builder already supplies persistence.

## Advice

If a reload reveals the edit, suggest a focused refresh or cache invalidation prompt and explain the extra reads. Propose live updates only when immediate cross-session visibility matters. If the record never persisted, target the write and rollback feedback. Explain what happens to existing records, who sees changes and what stays local. Keep membership and privacy rules intact.

For a new product, build one create/read path before sharing and conflict handling. Exercise two synthetic teammates and a separate workspace in an isolated store. Open a second independent session before the edit. Save one record in the first. In the second, perform the precise action from the report without an extra refresh or focus change that might hide the bug. Check visible count and scope. Simulate a rejected edit and assert the stored version remains and the user sees recovery feedback. Confirm an unrelated workspace stays unchanged.
