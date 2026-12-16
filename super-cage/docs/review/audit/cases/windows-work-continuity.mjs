// Exercise the production workbench build with isolated Windows client state.
// Default mode records observations. --verify enforces the proposed behavior.
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { preview } from '../../../../ui/node_modules/vite/dist/node/index.js';
import { createWorkbench } from '../../../../ui/scripts/workbench-fixture.mjs';

const root = fileURLToPath(new URL('../../../../ui/', import.meta.url));
const server = await preview({ root, preview: { host: '127.0.0.1', port: 0, proxy: {} } });
const options = {
  url: `http://127.0.0.1:${server.httpServer.address().port}`,
  viewport: { width: 1440, height: 900 },
  clientContext: { mode: 'local', desktop_gateway: true, connection_id: 'local', client_platform: 'windows', server_platform: 'windows', connection: { state: 'connected' } },
};
const failures = [];

const setReady = state => Object.assign(state.status, {
  ready: true, vm_running: true, guest_system: 'debian-13', clients: ['codex'],
  safety: { gate: { mode: 'open', until: new Date(Date.now() + 3600000).toISOString() } },
});

const storedFocus = page => page.evaluate(() => {
  const key = Object.keys(localStorage).find(key => key.startsWith('cage-terminal-focus'));
  return key ? JSON.parse(localStorage.getItem(key)) : null;
});

async function resumeAfterSwitch(visit, returnToTerminal = false) {
  const terminalId = '0ca5000000000002';
  const threadId = 'c0d3c0d3-0000-4000-8000-000000000002';
  const { browser, page, state, errors } = await createWorkbench({
    ...options, codexSessions: true,
    beforeNavigate: async (page, state) => {
      setReady(state);
      state.codexHoldMs = 500;
      state.terminals[0].id = terminalId;
      state.codexSessions.find(item => item.id === threadId).terminal_id = terminalId;
      await page.route('**/api/firefox', route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
      await page.route('**/api/chatgpt-desktop**', route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
    },
  });
  try {
    const tab = page.locator('.workspace-sidebar').getByRole('tab', { name: /^电脑上打开的会话/ });
    const home = page.getByRole('heading', { name: 'Codex Cage 环境已就绪' });
    const visibleTerminal = page.locator('.terminal-lane:not([hidden])');
    await tab.click();
    await visibleTerminal.waitFor();
    assert.deepEqual(await storedFocus(page), { terminal: terminalId, conversation: threadId });
    let focusAfterVisit;
    if (visit) {
      await page.getByRole('button', { name: visit.button, exact: true }).click();
      await page.getByRole('region', { name: visit.region, exact: true }).waitFor();
      focusAfterVisit = (await storedFocus(page))?.terminal ?? null;
      if (returnToTerminal) {
        await tab.click();
        await visibleTerminal.waitFor();
        assert.equal((await storedFocus(page)).terminal, terminalId);
      }
    }
    await page.reload();
    let automaticallyResumed;
    if (visit && !returnToTerminal) {
      await tab.waitFor();
      assert.equal(state.terminals[0].id, terminalId);
      assert.equal(state.terminals[0].closed, false);
      automaticallyResumed = (await storedFocus(page))?.terminal === terminalId;
      if (!automaticallyResumed) {
        await home.waitFor();
        assert.equal(await visibleTerminal.count(), 0);
        await tab.click();
        failures.push(`Reopening after ${visit.button} did not return to the original terminal`);
      }
      await visibleTerminal.waitFor();
      assert.equal((await storedFocus(page)).terminal, terminalId);
    } else {
      await visibleTerminal.waitFor();
      assert.equal((await storedFocus(page)).terminal, terminalId);
      automaticallyResumed = true;
    }
    const reopenRequests = state.requests.filter(req => req.method === 'POST' && (
      req.path === '/terminals' || req.path === '/cli/sessions' || /\/cli\/sessions\/.*\/open$/.test(req.path)
    ));
    assert.equal(reopenRequests.length, 0);
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({ check: 'resume-after-switch', visit: visit?.button ?? 'none', returnToTerminal, focusAfterVisit, automaticallyResumed }));
  } finally { await browser.close(); }
}

async function sameFolderTabs() {
  const paths = ['C:/沪/报价', 'D:/穗/报价'];
  const names = ['上海', '广州'];
  const { browser, page, state, errors } = await createWorkbench({
    ...options,
    beforeNavigate: async (_page, state) => {
      setReady(state);
      state.status.projects = paths;
      state.settings.workspace = paths[0];
      state.status.project_groups = paths.map((path, index) => ({ workspace: path, name: names[index], folders: [path] }));
    },
    browserRequest: async (route, path, body) => {
      if (path === '/browser/editor') {
        assert.ok(paths.includes(body.workspace));
        const tab = { id: 'editor-' + (state.tabs.length + 1), kind: 'editor', workspace: body.workspace, title: '文件编辑器', url: `http://127.0.0.1:18080/?folder=${encodeURIComponent(body.workspace)}` };
        state.tabs.push(tab);
        state.active = tab.id;
        return route.fulfill({ json: tab });
      }
      if (path === '/browser/activate') state.active = body.id;
      return route.fulfill({ json: { tabs: state.tabs, active: state.active } });
    },
  });
  try {
    for (const name of names) {
      await page.getByRole('button', { name: `打开 ${name} 的编辑器`, exact: true }).click();
      await page.locator('.browser-headers').getByRole('tab').last().waitFor();
    }
    const tabs = page.locator('.browser-headers').getByRole('tab');
    await tabs.nth(1).waitFor();
    assert.equal(await tabs.count(), 2);
    const titles = await tabs.evaluateAll(items => items.map(item => item.getAttribute('aria-label') || item.textContent.trim()));
    if (new Set(titles).size !== paths.length) failures.push('Open editor tabs for different projects have the same label');
    assert.deepEqual(state.tabs.map(tab => tab.workspace), paths);
    await page.getByRole('button', { name: '搜索标签页', exact: true }).click();
    const search = page.getByRole('dialog', { name: '搜索标签页' });
    const input = search.getByRole('textbox', { name: '搜索已打开的标签页' });
    const matches = {};
    for (const term of [...names, '沪']) {
      await input.fill(term);
      matches[term] = await search.locator('.all-tabs-results').getByRole('button').count();
    }
    for (const name of names) if (matches[name] !== 1) failures.push(`Searching for ${name} should find its editor tab`);
    await input.fill('报价');
    const results = search.locator('.all-tabs-results').getByRole('button');
    await results.nth(1).waitFor();
    assert.equal(await results.count(), 2);
    const selection = page.waitForRequest(req => req.url().endsWith('/api/browser/activate'));
    await results.first().click();
    assert.equal((await selection).postDataJSON().id, 'editor-1');
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({ check: 'same-folder-tabs', titles, matches: { ...matches, 报价: 2 }, directories: paths }));
  } finally { await browser.close(); }
}

try {
  const firefox = { button: '独立 Firefox', region: '独立 Firefox' };
  const chatgpt = { button: 'ChatGPT / Codex', region: 'ChatGPT / Codex' };
  await resumeAfterSwitch(null);
  await resumeAfterSwitch(firefox);
  await resumeAfterSwitch(chatgpt);
  await resumeAfterSwitch(firefox, true);
  await sameFolderTabs();
  if (process.argv.includes('--verify')) assert.deepEqual(failures, []);
} finally { await server.close(); }
