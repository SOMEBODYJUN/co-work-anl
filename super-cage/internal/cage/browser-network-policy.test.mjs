import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const agent = readFileSync(new URL("./browser-agent.mjs", import.meta.url), "utf8");
const services = readFileSync(new URL("./guest-services.sh", import.meta.url), "utf8");

test("the persistent Chromium browser keeps Secure DNS behind Cage", () => {
  const flags = agent.slice(agent.indexOf("const flags = ["), agent.indexOf("];\nconst freshProfile"));
  assert.match(flags, /"--dns-over-https-mode=off"/);
  assert.match(services, /PasswordManagerEnabled":false,"DnsOverHttpsMode":"off"/);
});
