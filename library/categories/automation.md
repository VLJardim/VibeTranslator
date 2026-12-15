# Automation and integrations

Scheduled tasks, webhooks, notifications, low-code workflows and service connectors.

## Research

Identify the event, schedule and time zone, a recognizable field, expected recipient and last successful step. Inspect the active workflow export or trigger registration, filters, mapping, worker, retry policy and destination acknowledgement. Follow one sanitized event from source to effect. Distinguish published and draft workflow revisions.

- “Everyone got pinged twice” may be overlapping schedules, trigger fan-out, a redelivery or a successful send followed by an acknowledgement timeout. Compare source event, run and delivery counts and where completion is recorded.
- “Yesterday's rows are missing” suggests a boundary, pagination, cursor advance before completion or partial-batch retry. Inspect inclusive endpoints and last successful checkpoint.
- “It stopped after the form changed” can be field renaming, an empty branch or a type conversion. Compare input and mapped payload shapes without real recipient data.

For a new workflow agree on source of truth, trigger frequency, effect, retry limits and what to do with an unprocessable event.

## Advice

Recommend the smallest affected trigger, mapping or checkpoint change. Explain which future runs are affected and whether replay might duplicate past actions. If delivery is ambiguous, ask for reconciliation or destination-supported deduplication before automatic resends. Do not promise exactly-once effects from a local flag alone.

Use a disabled copy or local harness with a fake clock and receiver. Feed the same event twice, a distinct event and a malformed payload. Assert expected payloads, counts and failed-item handling. For batches, interrupt between pages and verify resume without omissions. Keep all real messages and writes disabled. State which live connector behavior remains untested.
