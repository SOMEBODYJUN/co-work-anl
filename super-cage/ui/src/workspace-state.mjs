export function readLocal(key, fallback) {
  try {
    return JSON.parse(localStorage.getItem(key)) ?? fallback;
  } catch {
    return fallback;
  }
}

export function orderedTabs(tabs, saved) {
  const order = saved.order || [];
  return [...tabs].sort((a, b) => {
    const pinned =
      Number(Boolean(saved[b.id]?.pinned)) -
      Number(Boolean(saved[a.id]?.pinned));
    if (pinned) return pinned;
    const index = (id) =>
      order.includes(id) ? order.indexOf(id) : order.length;
    return index(a.id) - index(b.id);
  });
}

const clientMount = /^\/run\/cage-client-projects\/[0-9a-f]{32}$/;
const folderName = (path) => path?.split(/[\\/]/).filter(Boolean).at(-1);

export function rememberClientProjectName(share) {
  if (!clientMount.test(share.guest_path)) return;
  try { sessionStorage.setItem(share.guest_path, folderName(share.path)); }
  catch { /* The mount is usable without browser storage. */ }
}

export function projectGroups(status) {
  const groups = status?.project_groups || (status?.projects || []).map(path => ({ workspace: path, name: projectName(path), folders: [path] }));
  // Keep the saved group name intact for editing. Only collisions need a
  // path qualifier. Include as little of the host path as distinguishes them.
  const names = new Map();
  for (const group of groups) {
    const name = clientMount.test(group.workspace) ? projectName(group.workspace) : group.name || projectName(group.workspace);
    const peers = names.get(name) || [];
    peers.push(group);
    names.set(name, peers);
  }
  const labels = new Map();
  for (const [name, peers] of names) {
    if (peers.length < 2) continue;
    const paths = peers.map(({ workspace }) => {
      if (clientMount.test(workspace)) return [];
      const parts = workspace.split(/[\\/]/).filter(Boolean);
      if (parts.at(-1) === name) parts.pop();
      return parts;
    });
    paths.forEach((parts, i) => {
      let suffix;
      for (let n = 1; n <= parts.length; n++) {
        const candidate = parts.slice(-n).join("/");
        if (paths.every((path, j) => i === j || path.slice(-n).join("/") !== candidate)) {
          suffix = candidate;
          break;
        }
      }
      labels.set(peers[i], name + " · " + (suffix || (i + 1)));
    });
  }
  return labels.size ? groups.map(group => labels.has(group) ? { ...group, displayName: labels.get(group) } : group) : groups;
}

export function projectName(path, groups = []) {
  const group = groups.find(item => item.workspace === path || item.folders.includes(path));
  if (group?.displayName) return group.displayName;
  if (clientMount.test(path)) {
    try { return sessionStorage.getItem(path) || "本机共享项目"; }
    catch { return "本机共享项目"; }
  }
  return group?.name || folderName(path) || "新项目";
}

export function projectTabContext(path, groups) {
  const name = projectName(path, groups);
  const folder = projectName(path);
  const group = groups.find(item => item.folders.includes(path));
  return {
    projectLabel: group && group.workspace !== path && name !== folder ? name + " / " + folder : name,
    projectPath: clientMount.test(path) ? "" : path,
  };
}

export function tabMatches(tab, saved, query) {
  return [tabName(tab, saved), tab.projectLabel, tab.projectPath, tab.url]
    .filter(Boolean).join(" ").toLowerCase().includes(query.toLowerCase());
}

export function tabName(tab, saved, project) {
  return (tab.incognito ? "无痕 · " : "") + (
    saved[tab.id]?.title ||
    (tab.kind === "editor"
      ? `文件 · ${tab.projectLabel || (tab.workspace ? projectName(tab.workspace) : project)}`
      : tab.title) ||
    "新标签页"
  );
}

// The focused tab and its neighbour retain their screen positions on focus changes.
export function focusTab(layout, id) {
  if (layout.active === id) return layout;
  if (!id) return { active: "" };
  if (layout.other === id)
    return { active: id, other: layout.active, side: layout.side === "left" ? "right" : "left" };
  if (layout.other && id.startsWith("terminal:") !== layout.active.startsWith("terminal:") &&
      id.startsWith("terminal:") === layout.other.startsWith("terminal:"))
    return { ...focusTab(layout, layout.other), active: id };
  return { ...layout, active: id };
}

export function splitTab(layout, tabs, id, side) {
  if (!tabs.some(tab => tab.id === id)) return layout;
  const opposite = layout.side === side ? layout.other : layout.active;
  const other = [opposite, layout.other, layout.active, ...tabs.map(tab => tab.id)]
    .find(candidate => candidate !== id && tabs.some(tab => tab.id === candidate));
  return other ? { active: id, other, side } : layout;
}
