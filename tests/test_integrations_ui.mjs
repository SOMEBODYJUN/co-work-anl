// Usage after a frontend build: node tests/test_integrations_ui.mjs <desktop-root>
import assert from "node:assert/strict";
import { mkdtemp, readFile, rm } from "node:fs/promises";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { test } from "node:test";
import { pathToFileURL } from "node:url";

test("两个管理器的同一组件可读取真实 Skill Dock MCP 服务并进行引用", {
  skip: !process.argv[2] && "需要提供编译工作目录",
  timeout: 20000,
}, async () => {
  const directory = resolve(process.argv[2]);
  const harness = join(directory, "harnesskit");
  const dock = join(directory, "skill-dock");
  const requireDock = createRequire(join(dock, "package.json"));
  const { Client } = requireDock("@modelcontextprotocol/sdk/client/index.js");
  const { StdioClientTransport } = requireDock("@modelcontextprotocol/sdk/client/stdio.js");
  const { JSDOM } = createRequire(join(harness, "package.json"))("jsdom");
  const host = new JSDOM("<div id='host'></div>");
  globalThis.document = host.window.document;
  globalThis.Option = host.window.Option;
  host.window.HTMLElement.prototype.scrollIntoView = () => {};
  const home = await mkdtemp(join(tmpdir(), "pp ui "));
  const client = new Client({ name:"pp-test", version:"1" });
  try {
    const entry = join(dock, "dist/server.mjs");
    await client.connect(new StdioClientTransport({
      command: process.execPath, args: [entry, "--data-dir=" + home], cwd: home,
      env: { HOME: home, USERPROFILE: home, ANTIGRAVITY_WORKSPACE: home },
    }));
    const ui = await client.readResource({uri:"ui://skill-dock/app.html"});
    assert.match(ui.contents[0].text, /pp-dialog/);
    const { structuredContent: data } = await client.callTool({name:"pp_catalog", arguments:{}});
    const root = await readFile(join(harness, "crates/hk-desktop/src/personal-proxy-root.txt"), "utf8");
    assert.equal(root, data.root);
    assert.deepEqual(data.catalog, JSON.parse(await readFile(join(root, "catalogs/capabilities.json"), "utf8")));
    const code = await readFile(join(harness, "src/pages/cards.mjs"));
    assert.deepEqual(code, await readFile(join(dock, "ui/src/cards.mjs")));
    const { mountCards } = await import(pathToFileURL(join(harness, "src/pages/cards.mjs")));
    const element = document.getElementById("host");
    let attached;
    let snapshot = data;
    const clear = mountCards(element, async () => snapshot, async text => { attached = text; });
    await Promise.resolve();
    const panel = element.shadowRoot;
    assert.equal(panel.querySelectorAll("article").length, data.catalog.capabilities.length);

    // Refresh with a synthetic, untrusted entry in memory. Never alter the real catalog.
    const card = {id:"pp-test",type:"workflow",category:"学习",name:"<img src=x>",path:"skills/test",
      actions:[{id:"lookup",label:"检索",prompt:"引用我的笔记。"}]};
    snapshot = {root,catalog:{schema_version:1,capabilities:[card]}};
    panel.querySelector(".row button").click();
    await Promise.resolve();
    assert.equal(panel.querySelector("article h3").textContent, card.name);
    assert.equal(panel.querySelector("article img"), null);
    const search = panel.querySelector("input[type=search]");
    for (const [word,count] of [["不存在",0], ["检索",1]]) {
      search.value = word;
      search.dispatchEvent(new host.window.Event("input"));
      assert.equal(panel.querySelectorAll("article").length, count);
    }
    const types = panel.querySelector('select[aria-label="全部类型"]');
    types.value = "workflow";
    types.dispatchEvent(new host.window.Event("change"));
    const drag = new host.window.Event("dragstart");
    let text;
    drag.dataTransfer = { setData(type, value) { assert.equal(type,"text/plain"); text = value; } };
    panel.querySelector(".action .ref").dispatchEvent(drag);
    assert.ok(text.includes("[pp-test/lookup]") && text.includes(card.actions[0].prompt));
    panel.querySelector(".action .ref + button").click();
    await Promise.resolve();
    assert.equal(attached,text);
    clear();
    assert.equal(panel.childElementCount, 0);
  } finally {
    await client.close();
    host.window.close();
    await rm(home, { recursive:true, force:true });
  }
});
