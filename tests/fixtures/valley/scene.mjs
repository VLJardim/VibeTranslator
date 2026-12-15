import { glide, walk } from "./motion.mjs";

const movement = { walk, glide };

export function loadArea(campaign, id, engine) {
  const area = campaign.areas[id];
  const move = movement[area.mode];
  const trees = engine.loadTrees(area.trees);
  return function frame(player, tick, camera) {
    const input = engine.sampleInput(tick);
    move(player, input, tick);
    engine.drawGround(camera);
    for (let layer = 0; layer < (area.layers ?? 1); layer++) {
      engine.drawCanopy(trees, layer, camera);
    }
    engine.present(camera, player);
  };
}
