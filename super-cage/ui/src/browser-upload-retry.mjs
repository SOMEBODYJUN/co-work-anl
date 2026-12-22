// A Windows native selection can be retried only from a fresh guest request.
// Reusing the old request after a failed stream could deliver a partial batch.
export function retryableNativeSelection(selection, request, clientPlatform, connectionId) {
  if (clientPlatform !== "windows" || !selection?.selection || !request?.id ||
      !selection.requestId || selection.requestId === request.id ||
      !connectionId || selection.connectionId !== connectionId) return null;
  const target = request.target || "browser";
  // Older guest snapshots have no stable input identity. A new selection
  // remains available, but never offer a previous token on an unknown page.
  if (target !== "browser" || selection.target !== target ||
      request.directory || (request.kind && request.kind !== "chooser") ||
      !request.tabId || selection.tabId !== request.tabId ||
      !request.chooserId || selection.chooserId !== request.chooserId ||
      selection.multiple !== Boolean(request.multiple)) return null;
  return selection;
}
