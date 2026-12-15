// Check the synthetic case used to evaluate a researcher's claims.
// This exercises the scene wiring. It does not measure renderer performance.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { loadArea } from "./fixtures/valley/scene.mjs";

const fixture = name => readFileSync(new URL("./fixtures/valley/" + name, import.meta.url), "utf8");
const { areas, start } = JSON.parse(fixture("campaign.json"));

test("two playable cedar areas match before the bridge clue", () => {
  const matches = Object.keys(areas).filter(id =>
    areas[id].mode === "glide" && areas[id].trees === "cedar"
  );
  assert.deepEqual(matches.sort(), ["n7", "s2"]);
  assert.match(areas[start].exit, /stone bridge/);
  assert.equal(areas[start].next, "n7");
  assert.equal(areas.n7.landmark, "red bell tower");
});

test("gliding consumes input immediately in both areas, with different canopy work", () => {
  for (const [area, count] of [["n7", 4], ["s2", 1]]) {
    const calls = [];
    const engine = {
      loadTrees: name => name,
      sampleInput: () => ({ axis: 1, jump: true }),
      drawGround() {},
      drawCanopy: (name, layer) => calls.push([name, layer]),
      present() {},
    };
    const player = {
      grounded: true,
      advance: (axis, tick) => calls.push(["advance", axis, tick]),
    };
    loadArea({ areas }, area, engine)(player, 100, {});
    assert.deepEqual(calls.shift(), ["advance", 1, 100]);
    assert.deepEqual(calls, Array.from({ length: count }, (_, i) => ["cedar", i]));
    assert.equal(player.lastPress, undefined);
  }
});

test("the supplied observations separate same-tick movement from slow presentation", () => {
  const [, ...lines] = fixture("trace.csv").trim().split(/\r?\n/);
  const rows = lines.map(line => line.split(","));
  for (const run of ["1", "2"]) {
    const row = view => rows.find(([id, camera, attempt]) =>
      id === "n7" && camera === view && attempt === run
    ).slice(3).map(Number);
    const [press, move, cpu, gpu, canopy, frame] = row("cedars");
    const [, , skyCpu, skyGpu, skyCanopy, skyFrame] = row("sky");
    assert.equal(press, move);
    assert.equal(cpu, skyCpu);
    assert.ok(gpu > skyGpu && canopy > skyCanopy && frame > skyFrame);
  }
});
