# Embedded systems and IoT

Device firmware, sensors, local queues, connectivity and power-cycle behavior.

## Research

Identify the board revision, firmware target, visible indicator, power state, trigger and elapsed time. Follow board configuration and hardware abstraction into task scheduling, state transitions, persistent storage, communication and acknowledgements. Separate simulator configuration from the deployed build. Inspect available traces only.

- “It freezes after a while” may be a blocked task, timer rollover, full queue, resource exhaustion or repeated reset. Compare last event, queue depth, uptime and reset reason.
- “It forgets readings when Wi-Fi drops” can mean samples were never captured, overwritten before upload or cleared before acknowledgement. Trace sample IDs across capture, storage, reboot and replay.
- “The reading jumps” can reflect units, sampling interval, calibration or conversion. Compare a known input against raw and converted values.

For a new device specify sample rate, memory limits, retention and loss policy, power state and supported SDK. Ask which data may be discarded if capacity is reached.

## Advice

For data loss, recommend the smallest change to the failing transition. Explain how retention affects memory, flash wear, power and delayed delivery. For scheduling issues distinguish missing deadlines from missing samples. Preserve existing hardware limits and isolate device-dependent assumptions.

Use a simulator with a controlled clock, fake sensor and receiver. For retries, interrupt connectivity and reconnect. Verify retained IDs, replay order and acknowledged messages against the agreed delivery policy. Test overflow or restart only when relevant, without assuming persistent storage. For timing include a boundary or rollover. State what requires physical measurement, such as battery drain. Avoid any real device writes in a diagnostic.
