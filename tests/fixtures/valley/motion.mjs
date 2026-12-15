export function walk(player, input, tick) {
  const bufferTicks = 5;
  if (input.jump) player.lastPress = tick;
  if (player.grounded && tick - player.lastPress < bufferTicks) {
    player.jump();
    player.lastPress = -Infinity;
  }
  player.advance(input.axis, tick);
}

export function glide(player, input, tick) {
  player.advance(input.axis, tick);
}
