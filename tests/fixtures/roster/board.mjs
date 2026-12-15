import { list } from './storage.mjs';

export function schedule(store, group) {
  let cards;
  const refresh = () => { cards = list(store, group); };
  refresh();
  return {
    activeTab: 'Shifts',
    onWindowFocus: refresh,
    onTabReturn: () => cards,
    read: () => cards
  };
}
