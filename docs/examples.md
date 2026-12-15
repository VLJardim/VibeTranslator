# Worked examples

[Return to VibeTranslator](../README.md) · [Install](install.md)

- [Coming back after a fix](#coming-back-after-a-fix) — a passing test missed the screen people use.
- [Finding the laggy forest](#finding-the-laggy-forest) — distinguish a delay in the controls from a slow frame.
- [From Codex to Lovable](#from-codex-to-lovable) — turn a new idea into a mobile website brief.

## Coming back after a fix

Paste the builder's reply and describe what you tried. Keep the same chat when possible.

> The builder says its tests passed. My coworker still has to reload Shifts. If they switch windows, it works.

In the [sample project](../tests/fixtures/roster), the passing check exercised preview v18. Live v17 reads a cached list when someone returns to Shifts inside the app. Switching windows triggers a different handler and hides the problem.

The useful next prompt targets that difference. The proposed change adds one read on return and leaves the backend alone.

```text
Fix Home → Shifts locally in the live entry from deploy.json. The
checks in checks.txt cover preview. Do not deploy or change storage.

Add a repeatable regression test using board.mjs with a fresh store.
Open group A's schedule, add "Morning" to A and "Private" to B, then
call onTabReturn without a window-focus event. Expect the return value
and read() to show only "Morning" once. Test window focus separately.

Show the failure first. If confirmed, refresh the cached list on tab
return and return the updated titles. If it passes already, trace the
navigation event before editing. Rerun and report expected vs actual
and pass/fail. Supply the test and one clean rerun command even if
execution is blocked. Identify any gaps.
```

## Finding the laggy forest

> I'm floating around that bit with loads of trees and it's kinda laggy.

Try this with [the game skill](../.agents/skills/vibe-games/SKILL.md) and [this small synthetic project](../tests/fixtures/valley). Give it the project folder as the game source and name Codex as the destination.

**Researcher** · Two areas have cedars and gliding. Did you just cross a stone bridge or ride a lift?

**You** · The bridge. It happens when I turn toward the trees beside the red bell tower.

**Finding** · The [map](../tests/fixtures/valley/campaign.json) identifies area `n7`. In the [sample timings](../tests/fixtures/valley/trace.csv), facing the trees raises frame time from 9–10 ms to 38–40 ms. Movement starts on the same tick in both views. The [jump buffer](../tests/fixtures/valley/motion.mjs) belongs to walking, while this area uses gliding.

**Suggested prompt** · Measure the [canopy drawing loop](../tests/fixtures/valley/scene.mjs) before changing controls. The comparison temporarily reduces foliage in a test run. It preserves the shipped scene and helps distinguish the cost of drawing several layers from the cost of a single layer.

```text
Diagnose the slowdown when gliding past the red bell tower in n7.
Keep the shipped foliage, movement, camera and other areas unchanged.

1. Locate n7 in campaign.json and the drawCanopy loop in scene.mjs.
   Use trace.csv as a lead. The recorded canopy GPU time rises from
   1 ms facing sky to 29–31 ms facing trees. The cause is still open.
2. Create a resettable automated replay of the same turn on fixed
   settings. Compare sky and trees, then four layers against one in
   a test-only override. Repeat in s2 as a control.
3. Assert that the selected layer count, input tick and camera path
   match each case. Report frame and canopy GPU times across runs.
   If both fall beyond normal variation only in the reduced-layer run,
   investigate repeated drawing. If one layer stays slow, inspect the
   draw itself. Mark unstable controls or missing GPU data inconclusive.

Deliver the check with one rerun command. Run it where possible and
report expected vs actual values and pass/fail for the assertions.
If the renderer is unavailable, supply the check and label actual
performance unverified. Keep any proposed fix separate.
```

The example uses invented timings for testing the skill. The fixture has no GPU renderer.

## From Codex to Lovable

**You**

> `$vibe-translator` I'm in Codex. I want a little thing where I chuck a café in a list and tap a heart so I don't forget it. Dead simple on my phone.

**VibeTranslator**

> Do you want a website you open on your phone, an app you install, or a feature in an existing app?

**You**

> A new mobile website.

**VibeTranslator**

> Where will you paste the prompt?

**You**

> Lovable. Type a name, see all my cafés, filter by hearts. Remember them when I reopen the same browser. No maps or accounts.

**Suggested prompt** · Browser storage keeps the list on this phone without a login. Clearing site data will erase saved cafés. Ask for a saved test so you can repeat it after a change. Use [Lovable's testing tools](https://docs.lovable.dev/features/testing) to check the layout in a browser.

```text
Build a mobile-first website for saving favorite cafés. Keep it to one
screen with a name field, an Add button, All and Hearted filters, and a
list with a labeled heart toggle on each row. No maps or accounts.

1. Make the list work. Start empty. Trim names and reject blank entries.
   Adding a name should put one unhearted café in All. Use touch targets
   that stay within the screen even when a name wraps.
2. Add favorites and persistence. Hearted shows only selected cafés.
   Unhearting one removes it from that view and keeps it in All. Save
   names and heart states in localStorage so they survive reopening the
   same browser. Assume the list stays on this device.

Deliver a saved automated regression test against the actual UI.
Use a fresh, isolated browser profile per run and discard it afterward.

- Submit spaces. Expect zero rows.
- Add "  Luna  " and "Oak". Expect rows named "Luna" and "Oak" with
  neither heart selected.
- Heart Luna. Expect only Luna under Hearted. Reopen the site in the
  same profile. Expect both names in All and only Luna selected.
- Unheart Luna in Hearted. Expect no favorites. Switch to All and
  expect both cafés to remain.
- At 320 px wide, add "The Little Coffee House by the Old Harbour".
  Assert its heart stays on screen and toggles without horizontal scroll.

Show expected and actual results with a pass or fail for each case.
Give me one way to rerun the check. Run it if possible, fix failures
and rerun. If blocked, still supply the check and say what remains
unverified and why.
```
