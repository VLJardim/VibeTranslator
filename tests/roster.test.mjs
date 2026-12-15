// The fixture deliberately preserves a stale live view. A passing preview check
// cannot establish whether the same action works in the reported build.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { add } from "./fixtures/roster/storage.mjs";

const fixture = file => new URL("./fixtures/roster/" + file, import.meta.url);
const builds = JSON.parse(readFileSync(fixture("deploy.json"), "utf8"));

async function returnToShifts(build, switchWindows = false) {
  const { schedule } = await import(fixture(build.schedule));
  const store = [];
  const coworker = schedule(store, "A");
  assert.deepEqual(coworker.read(), []);
  add(store, "A", "Morning");
  add(store, "B", "Private");
  if (switchWindows) coworker.onWindowFocus();
  return { onReturn: coworker.onTabReturn(), visible: coworker.read() };
}

const expected = { onReturn: ["Morning"], visible: ["Morning"] };

test("the supplied passing result covers the preview entry", async () => {
  const report = readFileSync(fixture("checks.txt"), "utf8");
  assert.ok(report.includes("release=" + builds.preview.version + " environment=preview"));
  assert.deepEqual(await returnToShifts(builds.preview), expected);
});

test("a window focus event masks the stale in-app tab in the live entry", async () => {
  assert.deepEqual(await returnToShifts(builds.live), { onReturn: [], visible: [] });
  assert.deepEqual(await returnToShifts(builds.live, true), expected);
});
