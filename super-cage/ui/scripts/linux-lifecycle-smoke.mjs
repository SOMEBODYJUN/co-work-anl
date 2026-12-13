import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const clientContext = {
  mode: "local", desktop_gateway: true, connection_id: "linux-lifecycle",
  client_platform: "linux", server_platform: "linux", connection: { state: "connected" },
};
const project = "/home/cage/projects/acceptance";
const title = "检查项目说明";
const sessionID = "c0d3c0d3-0000-4000-8000-000000000001";
const calls = [];
let profile;

async function openWorkbench() {
  return createWorkbench({
    clientContext,
    codexSessions: true,
    nativeRequest: ({ action }) => { if (action === "quitNow") calls.push("quit"); },
    beforeNavigate: async (page, state) => {
      if (profile) {
        state.settings = structuredClone(profile.settings);
        state.codexSessions = structuredClone(profile.sessions);
      } else {
        state.settings.workspace = project;
        state.codexSessions = [];
      }
      Object.assign(state.status, {
        guest_system: "debian-13", clients: ["codex"],
        projects: [project], environment_directory: project,
      });
      state.terminals = [];
      state.codexHoldMs = 1000;

      await page.route("**/api/start", async (route) => {
        const id = `start-${calls.length}`;
        calls.push("start");
        state.status.job = { id, kind: "start", running: false };
        state.status.vm_running = true;
        state.status.ready = true;
        state.status.safety = { gate: { mode: "closed" } };
        await route.fulfill({ json: { id } });
      });
      await page.route("**/api/stop", async (route) => {
        const id = `stop-${calls.length}`;
        calls.push("stop");
        state.status.job = { id, kind: "stop", running: true };
        await route.fulfill({ json: { id } });
      });
    },
  });
}

async function start(workbench) {
  const { page } = workbench;
  await page.getByRole("button", { name: "启动 Codex Cage 环境", exact: true }).click();
  await page.getByRole("heading", { name: "Codex Cage 环境已就绪 · 外网暂停", exact: true }).waitFor();
}

async function stopFromQuitDialog(workbench) {
  const { page, state, errors } = workbench;
  const quitCount = calls.filter(call => call === "quit").length;
  await page.evaluate(() => { void window.cageNativeAction("quit"); });
  const dialog = page.getByRole("dialog", { name: "退出 Codex Cage", exact: true });
  const stopped = page.waitForResponse("**/api/stop");
  await dialog.getByRole("button", { name: "停止环境并退出", exact: true }).click();
  await stopped;
  await page.waitForResponse("**/api/status");
  assert.equal(calls.filter(call => call === "quit").length, quitCount, "native quit happened before the stop job completed");
  state.status.job.running = false;
  state.status.vm_running = false;
  state.status.ready = false;
  state.terminals = [];
  for (const session of state.codexSessions) {
    delete session.terminal_id;
    session.owner = "";
  }
  const deadline = Date.now() + 5000;
  while (calls.filter(call => call === "quit").length === quitCount && Date.now() < deadline) {
    await new Promise(resolve => setTimeout(resolve, 25));
  }
  assert.equal(calls.filter(call => call === "quit").length, quitCount + 1, "normal shutdown did not request native quit");
  assert.deepEqual(errors, []);
  profile = { settings: state.settings, sessions: state.codexSessions };
}

const first = await openWorkbench();
try {
  await start(first);
  first.state.codexSessions.push({
    id: sessionID, provider: "codex", workspace: project, title,
    owner: "", running: false, active: false, revision: 1,
    updated_at: new Date().toISOString(),
    turns: [{ id: "first-turn", prompt: "检查 README", text: "已检查。", status: "completed" }],
  });
  await first.page.locator(".workspace-sidebar").getByRole("button", { name: new RegExp(`^${title}`) }).waitFor();
  await stopFromQuitDialog(first);
} finally {
  await first.browser.close();
}

const reopened = await openWorkbench();
try {
  await start(reopened);
  const sessions = reopened.page.locator(".workspace-sidebar");
  const row = sessions.getByRole("button", { name: new RegExp(`^${title}`) });
  await row.waitFor();
  assert.equal(await row.count(), 1);
  const open = reopened.page.waitForResponse(`**/api/cli/sessions/${sessionID}/open`);
  await row.click();
  assert.equal((await open).status(), 200);
  await sessions.getByRole("tab", { name: new RegExp(`^${title}`) }).waitFor();
  assert.equal(reopened.state.settings.workspace, project);
  await stopFromQuitDialog(reopened);
  assert.deepEqual(calls, ["start", "stop", "quit", "start", "stop", "quit"]);
  console.log("PASS: Linux workbench starts, waits for the guest to stop before quitting, and reopens the original project and Codex session after a fresh launch.");
} finally {
  await reopened.browser.close();
}
