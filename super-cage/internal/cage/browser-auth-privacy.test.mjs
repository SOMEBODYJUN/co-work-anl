import test from "node:test";
import assert from "node:assert/strict";
import { isSensitiveAuthURL, safeAuthPublicURL } from "./browser-auth-privacy.mjs";

test("OpenAI OAuth URLs are never eligible for restore or public query state", () => {
  for (const url of [
    "https://auth.openai.com/oauth/authorize?state=secret&code=one",
    "https://chatgpt.com/auth/login?next=%2F&token=secret",
    "https://www.chatgpt.com/login?access_token=secret",
    "https://chatgpt.com/callback#code=secret&state=secret",
    "https://auth.openai.com./oauth/authorize?code=secret",
  ]) assert.equal(isSensitiveAuthURL(url), true);
  assert.equal(isSensitiveAuthURL("https://chatgpt.com/c/abc"), false);
  assert.equal(isSensitiveAuthURL("https://auth.openai.com/docs"), false);
});

test("sanitized public URL keeps only the origin", () => {
  assert.equal(safeAuthPublicURL("https://auth.openai.com/oauth/authorize?state=secret"), "https://auth.openai.com/");
});
