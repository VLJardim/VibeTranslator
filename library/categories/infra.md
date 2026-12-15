# Infrastructure and delivery

Build pipelines, repeatable provisioning, deployment configuration and service readiness.

## Research

Locate the affected environment, stage, revision and last known working run. Trace pipeline triggers and dependencies, build inputs, artifact identity, environment overlays, startup command and health checks using project files and supplied sanitized logs. Inspect configuration names only, never secret values. Stay with local evidence.

- “Green build, old site” may involve the wrong branch, stale artifact, deployment targeting, cache or routing. Compare intended revision, built artifact fingerprint and reported running revision before recommending a rebuild.
- “It restarts forever” could be process exit, slow startup, wrong health endpoint or a dependency not ready. Compare lifecycle events to startup and readiness timing.
- “Setup only works once” suggests unmanaged state, unstable identifiers or irreversible ordering. Check expected changes on a second dry run.

For a new environment identify the deployment unit, existing tooling, prerequisites, owner of persistent data, readiness criteria and recovery path.

## Advice

Suggest a trace of artifact identity before changing rollout behavior. Distinguish readiness from process liveness and explain effects on availability, rollout time and rollback. For configuration drift target the smallest owning overlay. Keep production changes, deletion and deployment out of verification.

Use a disposable local environment or offline plan. For rollout issues verify the artifact matches a known revision and a mismatched artifact is rejected. For startup issues check that the service stays unready until dependencies recover. For provisioning confirm a repeated plan yields the expected empty change set. State which runtime claims a dry run cannot establish.
