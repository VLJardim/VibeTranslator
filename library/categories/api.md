# Backend and APIs

Services, endpoints, database writes, concurrency, retries and background jobs.

## Research

Start at the visible operation or client call. Trace method and route version through handler, validation, transaction, constraints, queue and response. Check the active datastore configuration and contract tests. Distinguish a logical request from a particular delivery attempt. Use sanitized request IDs and synthetic examples.

- “It did it twice” could be two user actions, client replay after a lost reply, concurrent writes or worker redelivery. Compare logical operation IDs, committed records and downstream effects. A unique request ID per attempt cannot deduplicate a retry.
- “The slot was free” may reflect a stale read or two distinct users racing. Locate where exclusivity is enforced at commit. A retry key alone cannot prevent distinct bookings for one resource.
- “It times out” can mean queue wait, database contention, slow dependency or slow serialization. Separate request duration, work completion and response delivery.

For a new service define caller, inputs, success and error contracts, persistence lifetime and which invariants must hold across concurrent clients.

## Advice

For replay, suggest stable operation identity and atomic handling at the actual write boundary. Explain how a retried success differs from a legitimate new operation. For contention, suggest enforcing the business invariant with a predictable conflict response. State who consumes the contract and flag schema compatibility, existing rows and rollout risk. For a slow dependency measure its contribution before suggesting caching.

Use an isolated real datastore for transaction claims. Race two requests for the same resource and check the agreed responses and one stored result. Replay after a dropped reply, then submit an independent operation. Count emitted effects via a fake sink and state what the fake cannot prove. For a new endpoint include invalid input with zero writes.
