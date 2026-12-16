// Exercise the workbench's GUI project chooser with a simulated app request.
// --verify checks that selections survive a short poll failure and that the
// workbench shortcut cannot submit a second form into the graphical app.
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
const alpha = 'C:/Audit/Alpha';
const beta = 'C:/Audit/Beta';
const reference = 'D:/Audit/Reference';
const request = { id: '10101010-0000-4000-8000-000000000001', kind: 'chooser', directory: true, multiple: false };
const failures = [];
const chosen = dialog => dialog.locator('input[name="project"]:checked').inputValue();
const openProjectRequest = req => req.url().endsWith('/api/projects/open') && req.method() === 'POST';

async function scenario(name) {
  let queued = false;
  let failPoll = false;
  const bridge = [];
  const { page, state, browser, errors } = await createWorkbench({
    ...options,
    beforeNavigate: async (page, state) => {
      Object.assign(state.status, {
        ready: true, vm_running: true, guest_system: 'debian-13', clients: ['codex'], projects: [alpha, beta, reference],
        project_groups: [{ workspace: alpha, name: 'Alpha', folders: [alpha] }, { workspace: beta, name: 'Beta', folders: [beta, reference] }],
      });
      state.settings.workspace = alpha;
      await page.route('**/api/chatgpt-desktop', route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
      await page.route('**/api/firefox', route => route.fulfill({ json: { installed: true, running: true } }));
      await page.route('**/api/input/files/desktop/requests', async route => {
        if (failPoll) {
          failPoll = false;
          return route.fulfill({ status: 503, contentType: 'text/plain; charset=utf-8', body: '合成目录请求读取暂不可用' });
        }
        return route.fulfill({ json: { uploads: queued ? [request] : [], downloads: [], opens: [] } });
      });
      await page.route('**/api/input/files/directory', route => {
        bridge.push(route.request().postDataJSON());
        queued = false;
        return route.fulfill({ json: { ok: true } });
      });
      await page.route('**/api/input/files/cancel', route => {
        queued = false;
        return route.fulfill({ json: { ok: true } });
      });
    },
  });

  try {
    const separate = page.getByRole('dialog', { name: '打开项目', exact: true });
    if (name === 'standalone-shortcut') {
      await page.getByRole('heading', { name: /Codex Cage 环境已就绪/ }).waitFor();
      await page.keyboard.press('Control+o');
      await separate.waitFor();
      assert.equal(await chosen(separate), alpha);
      const submitted = page.waitForRequest(openProjectRequest);
      await separate.getByRole('button', { name: '打开项目', exact: true }).click();
      const payload = (await submitted).postDataJSON();
      assert.deepEqual(payload, { workspace: alpha, add: false, activate: true });
      await separate.waitFor({ state: 'detached' });
      assert.equal(bridge.length, 0);
      assert.deepEqual(errors, []);
      console.log(JSON.stringify({ name, selected: alpha, payload, bridge }));
      return;
    }
    await page.getByRole('region', { name: '项目 Beta', exact: true }).getByRole('button', { name: 'Beta', exact: true }).click();
    const sidebar = await page.locator('.current-project .project-disclosure').textContent();
    assert.equal(sidebar, 'Beta');
    await page.getByRole('button', { name: 'ChatGPT / Codex', exact: true }).click();
    await page.getByRole('region', { name: 'ChatGPT / Codex', exact: true }).waitFor();
    assert.equal(bridge.length, 0);
    const openRequests = state.requests.filter(item => item.method === 'POST' && /^(?:\/projects\/open|\/cli\/sessions\/.*\/open)$/.test(item.path));
    assert.equal(openRequests.length, 0);
    queued = true;
    const chooser = page.getByRole('dialog', { name: '选择工作项目', exact: true });
    await chooser.waitFor();
    const initialSelection = await chosen(chooser);
    const optionsOffered = await chooser.getByRole('radio').evaluateAll(items => items.map(item => item.value));
    assert.equal(await chooser.getByText(reference, { exact: false }).count(), 1);
    if (name !== 'use-default') {
      await chooser.getByText('Beta', { exact: true }).click();
      assert.equal(await chosen(chooser), beta);
    }
    let afterPoll;
    let chooserRemoved;
    if (name === 'poll-failure') {
      const failed = page.waitForResponse(resp => resp.url().endsWith('/api/input/files/desktop/requests') && resp.status() === 503);
      failPoll = true;
      await failed;
      const recovered = page.waitForResponse(resp => resp.url().endsWith('/api/input/files/desktop/requests') && resp.status() === 200);
      await page.getByText('合成目录请求读取暂不可用', { exact: true }).waitFor();
      chooserRemoved = !(await chooser.isVisible());
      await recovered;
      await chooser.waitFor();
      afterPoll = await chosen(chooser);
      if (afterPoll !== beta) failures.push('A temporary chooser poll failure reset the selected project');
    }
    if (name === 'shortcut') {
      await page.keyboard.press('Control+o');
      await separate.waitFor({ timeout: 1000 }).catch(error => {
        if (error.name !== 'TimeoutError') throw error;
      });
      const dialogs = await page.getByRole('dialog').count();
      const forms = await page.locator('[id="open-project"]').count();
      if (!(await separate.isVisible())) {
        assert.equal(await chosen(chooser), beta);
        assert.equal(bridge.length, 0);
        console.log(JSON.stringify({ name, dialogs, forms, bridge }));
        return;
      }
      const outer = await chosen(separate);
      const submitted = page.waitForRequest(openProjectRequest);
      await separate.getByRole('button', { name: '打开项目', exact: true }).click();
      const payload = (await submitted).postDataJSON();
      if (!payload.activate || payload.workspace !== outer) {
        await chooser.waitFor({ state: 'detached' });
        assert.equal(bridge.length, 1);
        failures.push('Workbench Open Project submitted the app chooser instead');
      }
      assert.deepEqual(errors, []);
      console.log(JSON.stringify({ name, dialogs, forms, outer, payload, bridge }));
      return;
    }
    const delivery = page.waitForResponse(reply => reply.url().endsWith('/api/input/files/directory'));
    await chooser.getByRole('button', { name: '使用此项目', exact: true }).click();
    assert.equal((await delivery).status(), 200);
    await chooser.waitFor({ state: 'detached' });
    assert.equal(bridge.length, 1);
    assert.equal(bridge[0].id, request.id);
    const open = state.requests.filter(item => item.method === 'POST' && item.path === '/projects/open');
    assert.deepEqual(open.map(item => item.body), [{ workspace: bridge[0].workspace, add: false, activate: false }]);
    assert.equal(state.settings.workspace, alpha);
    assert.equal(await page.locator('.current-project .project-disclosure').textContent(), 'Beta');
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({ name, sidebar, initialSelection, optionsOffered, chooserRemoved, afterPoll, delivered: bridge[0].workspace, activate: open[0].body.activate }));
  } finally { await browser.close(); }
}

try {
  for (const name of ['standalone-shortcut', 'explicit', 'use-default', 'poll-failure', 'shortcut']) await scenario(name);
  if (process.argv.includes('--verify')) assert.deepEqual(failures, []);
} finally { await server.close(); }
