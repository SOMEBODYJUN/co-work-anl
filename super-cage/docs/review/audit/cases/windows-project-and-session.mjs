// Windows workbench navigation against the production build and isolated data.
// --verify reports the proposed behavior as assertions after all controls run.
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { preview } from '../../../../ui/node_modules/vite/dist/node/index.js';
import { createWorkbench } from '../../../../ui/scripts/workbench-fixture.mjs';

const root = fileURLToPath(new URL('../../../../ui/', import.meta.url));
const server = await preview({ root, preview: { host: '127.0.0.1', port: 0, proxy: {} } });
const settings = {
  url: `http://127.0.0.1:${server.httpServer.address().port}`,
  codexSessions: true,
  viewport: { width: 1440, height: 900 },
  clientContext: { mode: 'local', desktop_gateway: true, connection_id: 'local', client_platform: 'windows', server_platform: 'windows', connection: { state: 'connected' } },
};
const A = 'C:/Audit/Alpha', B = 'C:/Audit/Beta';
const failures = [];

function configure(state, sessionRows, terminals = []) {
  Object.assign(state.status, {
    ready: true, vm_running: true, guest_system: 'debian-13', clients: ['codex'],
    projects: [A, B],
    safety: { gate: { mode: 'open', until: new Date(Date.now() + 3600000).toISOString() } },
  });
  state.settings.workspace = A;
  state.terminals = terminals;
  state.codexSessions = sessionRows;
  state.codexHoldMs = 400;
}

function record(index, title, fields = {}) {
  return {
    id: `23456789-0000-4000-8000-${String(index).padStart(12, '0')}`,
    provider: 'codex', owner: '', running: false, active: false, workspace: A,
    title, updated_at: new Date(Date.UTC(2026, 11, 16, 8, 0, 60 - index)).toISOString(),
    revision: 1, generation: 'fixture', turns: [], ...fields,
  };
}

const workTab = (session, index) => ({
  id: `abcd00000000000${index}`, workspace: session.workspace, kind: 'codex',
  cli_session_id: session.id, cli_session_provider: 'codex', title: session.title, closed: false,
});

async function terminalFromEditor({ path, selectProject = false, kind = 'shell' }) {
  const project = path === A ? 'Alpha' : 'Beta';
  const { page, browser, state, errors } = await createWorkbench({
    ...settings,
    beforeNavigate: async (_page, state) => configure(state, []),
  });
  try {
    const group = page.getByRole('region', { name: `项目 ${project}`, exact: true });
    if (selectProject) await group.getByRole('button', { name: project, exact: true }).click();
    await group.getByRole('button', { name: `打开 ${project} 的编辑器`, exact: true }).click();
    await page.getByRole('tab', { name: `文件 · ${project}`, exact: true, selected: true }).waitFor();
    assert.equal(state.tabs.find(tab => tab.kind === 'editor').workspace, path);
    const selectedBefore = await page.locator('.current-project .project-disclosure').textContent();
    await page.keyboard.press('Control+Shift+Enter');
    const menu = page.getByRole('menu', { name: '新建终端' });
    const menuText = await menu.innerText();
    const response = page.waitForResponse(reply => new URL(reply.url()).pathname === '/api/terminals' && reply.request().method() === 'POST');
    const label = kind === 'codex' ? /^Codex (终端|会话)$/ : '普通终端';
    await menu.getByRole('menuitem', { name: label, exact: true }).click();
    const created = await response;
    assert.equal(created.status(), 200);
    const request = created.request().postDataJSON();
    assert.equal(request.kind, kind);
    assert.equal(state.terminals[0].workspace, request.workspace);
    assert.deepEqual(errors, []);
    if (selectProject || path === A) assert.equal(request.workspace, path);
    if (request.workspace !== path) failures.push(`${kind} started in ${request.workspace} from the ${project} editor`);
    console.log(JSON.stringify({ check: 'editor-terminal', editor: path, kind, selectedBefore, menu: menuText, workspace: request.workspace }));
  } finally { await browser.close(); }
}

async function reopenAfterReordering() {
  const rows = Array.from({ length: 7 }, (_, i) => record(i + 1, `开发会话 ${i + 1}`));
  const older = rows[6];
  for (const session of [rows[0], older]) Object.assign(session, { running: true, owner: 'desktop' });
  const fixture = await createWorkbench({
    ...settings,
    beforeNavigate: async (_page, state) => configure(state, rows, [workTab(rows[0], 1), workTab(older, 7)]),
  });
  const { page, browser, state, errors } = fixture;
  try {
    const project = page.getByRole('region', { name: '项目 Alpha', exact: true });
    const original = project.getByRole('tab', { name: /^开发会话 7/ });
    const recent = project.getByRole('tab', { name: /^开发会话 1/ });
    const terminal = page.locator('.terminal-lane:not([hidden])');
    await project.getByRole('button', { name: '展开显示', exact: true }).click();
    await original.click();
    await terminal.locator('.current-title').filter({ hasText: older.title }).waitFor();
    assert.equal(await original.getAttribute('aria-selected'), 'true');
    await project.locator('.sidebar-tab').nth(rows.length - 1).waitFor();
    const order = () => project.locator('.sidebar-tab > button:first-child').evaluateAll(buttons => buttons.map(button => button.getAttribute('aria-label')));
    const before = (await order()).findIndex(title => title?.startsWith(older.title));
    assert.ok(before >= 0);
    for (let index = before; index < rows.length - 1; index++) await original.press('Alt+ArrowDown');
    assert.ok((await order()).at(-1).startsWith(older.title));
    await project.getByRole('button', { name: '收起显示', exact: true }).click();
    await project.getByRole('button', { name: '展开显示', exact: true }).waitFor();
    const hiddenAfterCollapse = !(await original.isVisible());
    assert.equal(await terminal.locator('.current-title').textContent(), older.title);
    await page.reload();
    await terminal.locator('.current-title').filter({ hasText: older.title }).waitFor();
    await project.getByRole('button', { name: '展开显示', exact: true }).waitFor();
    const hiddenAfterReload = !(await original.isVisible());
    if (hiddenAfterReload) {
      assert.equal(await project.getByRole('tab', { selected: true }).count(), 0);
      await project.getByRole('button', { name: '展开显示', exact: true }).click();
    }
    assert.equal(await original.getAttribute('aria-selected'), 'true');
    await recent.click();
    await page.reload();
    await terminal.locator('.current-title').filter({ hasText: rows[0].title }).waitFor();
    assert.equal(await recent.getAttribute('aria-selected'), 'true');
    assert.equal(state.requests.filter(r => r.method === 'POST' && (r.path === '/terminals' || r.path.endsWith('/open'))).length, 0);
    assert.deepEqual(errors, []);
    if (hiddenAfterCollapse || hiddenAfterReload) failures.push('Sidebar hid the active session while its terminal remained visible');
    console.log(JSON.stringify({ check: 'reordered-session', hiddenAfterCollapse, hiddenAfterReload, topFiveControlSelected: true, openRequests: 0 }));
  } finally { await browser.close(); }
}

async function archiveFilter(keepOne) {
  const alpha = record(1, 'Alpha 昨天的会话', { archived: true });
  const beta = record(2, 'Beta 昨天的会话', { archived: true, workspace: B });
  const saved = record(3, 'Alpha 留作对照', { archived: true });
  const rows = keepOne ? [alpha, beta, saved] : [alpha, beta];
  const { page, browser, state, errors } = await createWorkbench({
    ...settings, beforeNavigate: async (_page, state) => configure(state, rows),
  });
  try {
    await page.getByRole('button', { name: '设置', exact: true }).click();
    await page.getByRole('navigation', { name: '设置分组' }).getByRole('button', { name: '已归档会话', exact: true }).click();
    const archive = page.getByRole('region', { name: '已归档会话', exact: true });
    await archive.getByText(alpha.title, { exact: true }).waitFor();
    const filter = archive.getByRole('combobox', { name: '项目筛选', exact: true });
    await filter.click();
    await page.getByRole('option', { name: 'Alpha', exact: true }).click();
    assert.equal(await archive.getByText(beta.title, { exact: true }).count(), 0);
    const row = archive.locator('.archived-session').filter({ hasText: alpha.title });
    await row.getByRole('button', { name: '取消归档', exact: true }).click();
    await archive.getByText('已取消归档 1 个会话。', { exact: true }).waitFor();
    assert.equal(await archive.getByText(alpha.title, { exact: true }).count(), 0);
    const showsUnselectedProject = await archive.getByText(beta.title, { exact: true }).isVisible();
    const filterLabel = (await filter.textContent()).trim();
    if (keepOne) {
      assert.equal(showsUnselectedProject, false);
      assert.equal(filterLabel, 'Alpha');
    }
    if (keepOne) assert.equal(await archive.getByText(saved.title, { exact: true }).count(), 1);
    const restores = state.requests.filter(r => r.method === 'POST' && r.path.endsWith('/restore'));
    assert.deepEqual(restores.map(r => r.path), [`/cli/sessions/${alpha.id}/restore`]);
    assert.deepEqual(errors, []);
    if (showsUnselectedProject) failures.push('Archive filter widened to all projects after the last selected project row was restored');
    console.log(JSON.stringify({ check: 'archive-filter', keepOne, filterLabel, showsUnselectedProject, restored: restores.length }));
  } finally { await browser.close(); }
}

try {
  await terminalFromEditor({ path: A });
  await terminalFromEditor({ path: B });
  await terminalFromEditor({ path: B, selectProject: true });
  await terminalFromEditor({ path: B, kind: 'codex' });
  await reopenAfterReordering();
  await archiveFilter(false);
  await archiveFilter(true);
  if (process.argv.includes('--verify')) assert.deepEqual(failures, []);
} finally { await server.close(); }
