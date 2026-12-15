import { list } from './storage.mjs';

export function schedule(store, group) {
  const refresh = () => list(store, group);
  return {
    activeTab: 'Shifts',
    onWindowFocus: refresh,
    onTabReturn: refresh,
    read: refresh
  };
}
