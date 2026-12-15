# Game development

Levels, movement, camera feel, frame pacing, streaming and multiplayer behavior.

## Research

Trace the playable area before diagnosing “lag.” Identify the engine, active build or playlist and level registry. Join landmarks and nearby actions to map regions, spawn points, scene transitions, dialogue or localized labels. Follow scene references, prefabs, attached scripts and overrides to the active controller, camera and environment settings. Confirm mode (walking, gliding, spectator), platform and whether it happens offline. A file named Forest or an unused input setting is weak evidence.

For “floating around in the bit with lots of trees,” first distinguish a location from a movement complaint. If two wooded areas fit, ask what they passed just before it. If the site is known but the symptom is still ambiguous, ask “Does the picture hitch even if you just turn the camera, or does the picture stay smooth while your character responds late or keeps drifting?”

- Compare matched clear and dense views with the same route, camera, device and settings. Inspect existing frame times and CPU/GPU timings. Spikes only on first entry suggest streaming, compilation or allocation. Sustained cost while facing foliage suggests visibility, shading or draw work. Check simulation time separately.
- Align input event, consumption tick, movement state, camera and presentation times. A queued press surviving a state change implicates buffering only if the active code retains and later consumes it. Immediate consumption with slow stopping suggests acceleration, drag or smoothing. Separate camera easing from player velocity and long frames from queue delay.
- For online-only snapping compare local prediction with server corrections and offline playback. Avoid prescribing network or rendering changes from the word “laggy.”

For a new mechanic identify the input, allowed states, simulation step and player-visible feedback in the chosen engine.

## Advice

Use the measured behavior to choose a change. When uncertain, suggest a replay and timing comparison. Explain that this separates slow pictures from delayed controls without changing the feel. If rendering dominates, narrow the change to the measured foliage pass or visibility range and explain possible pop-in. If the queue is implicated, constrain consumption, release or expiry to the relevant state. Test an early press held until landing, a canceled press, a fresh re-press and the exact expiry boundary. If drift dominates, discuss stopping distance and camera response separately. Avoid global physics edits to fix one scene.

For a new mechanic, propose one controllable test scene before content production. For a fix, use a fixed save, seed and input sequence in the affected and control areas. Compare frame-time percentiles and spikes, input-to-action ticks and release distance as relevant. Check a legitimate early press and an expired one when changing buffering. Keep camera, collision and unrelated movement consistent. Report missing timings as inconclusive.
