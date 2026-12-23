import { useSyncExternalStore } from "react";

export const isWindowVisible = () =>
  document.visibilityState !== "hidden" && window.cageWindowVisible !== false;

export function subscribeWindowVisibility(notify) {
  document.addEventListener("visibilitychange", notify);
  window.addEventListener("cage-window-visibility", notify);
  return () => {
    document.removeEventListener("visibilitychange", notify);
    window.removeEventListener("cage-window-visibility", notify);
  };
}

export function useWindowVisibility() {
  return useSyncExternalStore(subscribeWindowVisibility, isWindowVisible);
}
