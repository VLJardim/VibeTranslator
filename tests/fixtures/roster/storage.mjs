export function add(store, group, title) {
  store.push({group, title});
}
export function list(store, group) {
  return store.filter(x => x.group === group).map(x => x.title);
}
