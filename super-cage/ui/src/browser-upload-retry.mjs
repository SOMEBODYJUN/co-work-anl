// A Windows native selection can be retried only from a fresh guest request.
// Reusing the old request after a failed stream could deliver a partial batch.
export function retryableNativeSelection(selection, request, clientPlatform) {
  if (clientPlatform !== "windows" || !selection || !request) return null;
  const target = request.target || "browser";
  if (selection.target !== target || selection.requestId === request.id ||
      selection.multiple !== Boolean(request.multiple)) return null;
  return selection;
}
