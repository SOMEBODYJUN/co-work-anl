import test from "node:test";
import assert from "node:assert/strict";
import {
  agentLoginLinkRegex,
  terminalWebLinkRegex,
  claudeLoginLink,
  isAgentLoginLink,
  isClaudeLoginLink,
  isCodexAuthorizationLink,
} from "./terminal-login-link.mjs";

test("Claude login link validation remains strict and backward compatible", () => {
  const valid = "https://claude.ai/oauth/authorize?code=true&client_id=abc";
  assert.equal(isClaudeLoginLink(valid), true);
  assert.equal(isAgentLoginLink(valid), true);
  assert.equal(claudeLoginLink.test(valid), true);
  assert.equal(isClaudeLoginLink("https://claude.ai/chats"), false);
  assert.equal(isAgentLoginLink("https://claude.ai/chats"), false);
});

test("terminal login matching checks complete path segments, never a file name or query", () => {
  for (const path of [
    "openai/openai-python/blob/main/src/openai/_client.py",
    "org/repo/tree/main/client",
    "org/climate/docs/authors?next=/login#device",
    "org/repo/blob/main/authorize.js",
    "org/%ZZ/oauth",
  ]) {
    const url = `https://github.com/${path}`;
    assert.equal(agentLoginLinkRegex().exec(url)?.[0], url);
    assert.equal(isAgentLoginLink(url), false, path);
  }
  for (const path of ["OAuth2", "verification", "cli-login", "device-login", "%6Cogin", "cli"]) {
    assert.equal(isAgentLoginLink(`https://github.com/${path}/?state=1`), true, path);
  }
});

test("only official Codex authorization destinations use Firefox", () => {
  for (const address of [
    "https://auth.openai.com:443/oauth/authorize?state=private-fixture%2B42",
    "https://chatgpt.com/api/auth/signin/openai/?next=%2Fcodex",
    "https://platform.openai.com/auth/login",
  ]) {
    assert.equal(isCodexAuthorizationLink(address), true, address);
    assert.equal(agentLoginLinkRegex().exec(address)?.[0], address);
  }
  for (const address of [
    "http://auth.openai.com/oauth/authorize",
    "https://auth.openai.com.evil.test/oauth/authorize",
    "https://user@auth.openai.com/oauth/authorize",
    "https://auth.openai.com:8443/oauth/authorize",
    "https://auth.openai.com/oauth/authorize\n",
    "https://chatgpt.com/c/123?next=/auth/login",
    "https://platform.openai.com/docs",
  ]) assert.equal(isCodexAuthorizationLink(address), false, address);
});

test("Mainstream and custom agent OAuth/device links are matched while untrusted and regular links are rejected", () => {
  const allowed = [
    "https://auth.openai.com/oauth/authorize?client_id=codex",
    "https://auth.openai.com:443/oauth/authorize?client_id=codex",
    "https://platform.openai.com/auth/login",
    "https://accounts.google.com/o/oauth2/v2/auth?scope=openid",
    "https://antigravity.google/oauth/authorize?client_id=agy",
    "https://aistudio.google.com/oauth/authorize?client_id=agy",
    "https://github.com/login/device",
    "https://auth.githubcopilot.com/oauth/device",
    "https://chat.qwen.ai/authorize?user_code=ABCD-1234",
    "https://account.aliyun.com/login/oauth",
    "https://ampcode.com/auth/cli-login",
    "https://auth.cline.bot/login?state=1",
    "https://auth.mistral.ai/oauth/authorize?client_id=vibe",
    "https://code.kimi.com/auth/device?code=1234",
    "https://auth.factory.ai/oauth/authorize?client_id=droid",
    "https://pi.dev/login?code=xyz",
    "https://openrouter.ai/auth?callback_url=http://localhost",
  ];
  for (const url of allowed) {
    assert.equal(isAgentLoginLink(url), true, `expected allowed: ${url}`);
    assert.equal(agentLoginLinkRegex().exec(url)?.[0], url);
  }

  // Custom agent OAuth host
  const customURL = "https://sso.internal-agent.example/oauth/authorize?state=1";
  assert.equal(isAgentLoginLink(customURL), false);
  assert.equal(isAgentLoginLink(customURL, ["sso.internal-agent.example"]), true);
  assert.equal(agentLoginLinkRegex(["sso.internal-agent.example"]).exec(customURL)?.[0], customURL);

  // Reject unsafe schemes, ports, userinfo, untrusted hosts, and regular repository/query links
  const rejected = [
    "http://auth.openai.com/oauth/authorize?client_id=codex",
    "https://evil.example/oauth/authorize?client_id=codex",
    "https://user:pass@auth.openai.com/oauth/authorize?x=1",
    "  https://auth.openai.com:443/oauth/authorize?x=1  ",
    "https://auth.openai.com:0443/oauth/authorize?x=1",
    "https:\\\\auth.openai.com:443/oauth/authorize?x=1",
    "https://auth.openai.com:8443/oauth/authorize?x=1",
    "https://claude.ai:443/oauth/authorize?client_id=abc",
    "https://github.com/octocat/hello-world",
    "https://github.com/org/repo?tab=readme",
    "https://github.com/org/repo/issues?q=is%3Aopen",
    "https://chatgpt.com/c/12345?model=o3",
  ];
  for (const url of rejected) {
    assert.equal(isAgentLoginLink(url), false, `expected rejected: ${url}`);
  }
});

test("one xterm provider recognises printed previews without changing authorization classification", () => {
  const links = terminalWebLinkRegex();
  for (const url of ["http://localhost:5173/", "http://[::1]:8080/game", "http://127.0.0.1:8888/report?batch=1"]) {
    assert.equal(links.exec("Open (" + url + ").")?.[0], url);
    assert.equal(isAgentLoginLink(url), false);
  }
  const auth = "https://auth.openai.com/oauth/authorize?state=abc!123";
  assert.equal(links.exec(auth)?.[0], auth);
  assert.equal(links.exec("file:///home/user/a.txt"), null);
});
