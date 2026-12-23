// Match printed links in xterm's wrapped buffer. OSC 8 links also use this
// exact destination check before opening the guest's private login tab.
export const claudeLoginLink = /https:\/\/(?:claude\.ai|claude\.com|console\.anthropic\.com|platform\.claude\.com|platform\.anthropic\.com)\/(?:cai\/)?oauth\/authorize\/?\?[^\s"'<>\\\x1b]+/i;

export function isClaudeLoginLink(uri) {
  const match = claudeLoginLink.exec(uri);
  return uri.length <= 8192 && match?.[0] === uri;
}

// Codex device login prints a fixed page; the one-time code is entered there.
// Opening it in the user's own browser carries no token or callback.
export const codexDeviceLink = /https:\/\/auth\.openai\.com\/codex\/device(?![\w/?#.-])/;

export function isCodexDeviceLink(uri) {
  return uri === "https://auth.openai.com/codex/device";
}

export const BUILTIN_AGENT_LOGIN_HOSTS = [
  "auth.openai.com",
  "chatgpt.com",
  "platform.openai.com",
  "accounts.google.com",
  "oauth2.googleapis.com",
  "antigravity.google",
  "aistudio.google.com",
  "opencode.ai",
  "openrouter.ai",
  "github.com",
  "auth.githubcopilot.com",
  "chat.qwen.ai",
  "qwen.ai",
  "account.aliyun.com",
  "dashscope.console.aliyun.com",
  "ampcode.com",
  "sourcegraph.com",
  "app.cline.bot",
  "cline.bot",
  "auth.cline.bot",
  "cursor.com",
  "authenticator.cursor.sh",
  "console.mistral.ai",
  "auth.mistral.ai",
  "mistral.ai",
  "code.kimi.com",
  "kimi.com",
  "platform.moonshot.ai",
  "platform.moonshot.cn",
  "app.factory.ai",
  "auth.factory.ai",
  "factory.ai",
  "pi.dev",
];

const CLAUDE_HOSTS = new Set([
  "claude.ai",
  "claude.com",
  "console.anthropic.com",
  "platform.claude.com",
  "platform.anthropic.com",
]);

// Match the whole path segments accepted by agentAuthorizationURLOnly.
// A repository path such as /client/_client.py is an ordinary link.
const LOGIN_PATH_TOKENS = new Set([
  "oauth",
  "oauth2",
  "auth",
  "login",
  "device",
  "signin",
  "sign-in",
  "authorize",
  "verify",
  "verification",
  "cli",
  "cli-login",
  "device-login",
]);

function normalizedHosts(extraHosts = []) {
  const set = new Set(BUILTIN_AGENT_LOGIN_HOSTS);
  for (const host of extraHosts || []) {
    const clean = String(host || "").trim().toLowerCase();
    if (clean && /^[a-z0-9.-]+$/.test(clean) && !clean.includes("..")) {
      set.add(clean);
    }
  }
  return [...set];
}

function escapeRegex(value) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function hasStrictHTTPSAuthority(uri, allowDefaultPort = false) {
  if (typeof uri !== "string" || uri.length === 0 || uri.length > 8192) return false;
  if (uri !== uri.trim() || !/^https:\/\//i.test(uri)) return false;
  for (let i = 0; i < uri.length; i += 1) {
    const code = uri.charCodeAt(i);
    if (code <= 0x20 || code === 0x5c || code === 0x7f) return false;
  }
  let authority = uri.slice("https://".length).split(/[/?#]/, 1)[0];
  if (allowDefaultPort) authority = authority.replace(/:443$/, "");
  return Boolean(authority) && !authority.includes(":") && !authority.includes("@");
}

export function isCodexAuthorizationLink(uri) {
  if (!hasStrictHTTPSAuthority(uri, true) || !uri.startsWith("https://")) return false;
  const [, authority, rawPath] = /^https:\/\/([^/?#]+)([^?#]*)/.exec(uri);
  const path = rawPath.replace(/\/$/, "");
  switch (authority.toLowerCase().replace(/:443$/, "")) {
    case "auth.openai.com": return true;
    case "chatgpt.com": return ["/auth/login", "/api/auth/signin", "/api/auth/signin/openai"].includes(path);
    case "platform.openai.com": return path === "/auth/login";
    default: return false;
  }
}

export function isAgentLoginLink(uri, extraHosts = []) {
  // An explicit HTTPS default port stays inside Cage's controlled login
  // route. WebView2 must not send the harmless :443 spelling to an unmanaged
  // external window.
  if (!hasStrictHTTPSAuthority(uri, true)) return false;
  if (isClaudeLoginLink(uri)) return true;
  let parsed;
  try {
    parsed = new URL(uri);
  } catch {
    return false;
  }
  if (parsed.protocol !== "https:" || parsed.username || parsed.password || (parsed.port && parsed.port !== "443")) return false;
  const host = parsed.hostname.toLowerCase();
  if (CLAUDE_HOSTS.has(host)) return false;
  const allowed = new Set(normalizedHosts(extraHosts));
  if (!allowed.has(host)) return false;
  try {
    return decodeURIComponent(parsed.pathname).toLowerCase().split("/")
      .some((segment) => LOGIN_PATH_TOKENS.has(segment));
  } catch {
    return false;
  }
}

export function agentLoginLinkRegex(extraHosts = []) {
  const hosts = [...CLAUDE_HOSTS, ...normalizedHosts(extraHosts)].map(escapeRegex);
  return new RegExp(`https:\\/\\/(?:${hosts.join("|")})(?::443)?\\/[^\\s"'<>\\\\\\x1b]+`, "i");
}

// Register one provider. Match the complete authorization URL first, since
// its punctuation may be significant. Other printed URLs take the same
// confirmed guest route as explicit OSC 8 links.
export function terminalWebLinkRegex(extraHosts = []) {
  const general = /https?:\/\/[^\s"'<>\\`\x00-\x1f]*[^\s"'<>\\`\x00-\x1f.,:;!?)}\]。，；！？）]/;
  return new RegExp(agentLoginLinkRegex(extraHosts).source + "|" + general.source, "i");
}
