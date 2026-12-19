// URLs from ordinary Chromium navigation are still user data. OAuth state,
// authorization codes and access tokens must never become restore state or a
// public tab URL, even when the tab was not opened through LoginBrowser.
export function isSensitiveAuthURL(raw) {
  if (typeof raw !== "string") return false;
  try {
    const url = new URL(raw);
    const host = url.hostname.toLowerCase().replace(/\.$/, "");
    if (host !== "auth.openai.com" && host !== "chatgpt.com" && !host.endsWith(".chatgpt.com")) return false;
    const sensitiveKeys = ["state", "code", "token", "id_token", "access_token", "refresh_token"];
    let fragmentParams = new URLSearchParams();
    try {
      const fragment = url.hash.startsWith("#") ? url.hash.slice(1) : url.hash;
      fragmentParams = new URLSearchParams(fragment.startsWith("?") ? fragment.slice(1) : fragment);
    } catch {}
    return /(?:^|\/)(?:oauth|authorize|login|auth)(?:\/|$)/i.test(url.pathname) ||
      sensitiveKeys.some(key => url.searchParams.has(key) || fragmentParams.has(key));
  } catch {
    return false;
  }
}

export function safeAuthPublicURL(raw) {
  try { return new URL(raw).origin + "/"; } catch { return "about:blank"; }
}
