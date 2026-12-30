// One renderer, two read-only host adapters. Catalog values are always plain text.
const labels = { skill: "技能", mcp: "MCP", cli: "命令行", plugin: "插件", workflow: "工作流", agent: "智能体", web: "网页", desktop: "桌面" };
const typeLabel = type => Object.hasOwn(labels, type) ? labels[type] : type;
const list = value => Array.isArray(value) ? value : [];

export function filePath(root, relative) {
  const sep = root.includes("\\") ? "\\" : "/";
  if (!relative || typeof relative !== "string") return "";
  if (/^(?:[A-Za-z]:[\\/]|[\\/])/.test(relative)) return relative;
  return root.replace(/[\\/]$/, "") + sep + relative.replace(/[\\/]/g, sep);
}

export function reference(root, card, action) {
  const title = [card.name, action?.label].filter(Boolean).join(" · ");
  const key = [card.id, action?.id].filter(Boolean).join("/");
  const location = filePath(root, card.path);
  return [
    "请参考「" + title + "」 [" + key + "]。",
    location && "本机路径：" + location,
    action?.prompt || action?.description || card.entrypoints?.agent || card.description,
  ].filter(Boolean).join("\n");
}

function quote(value) {
  // Single-quote for PowerShell, including all Unicode smart quotes handled as delimiters.
  if (typeof value !== "string" || !value.trim() || /[\u0000-\u001f\u2018-\u201f]/u.test(value))
    throw new Error("请输入本机绝对路径，避免换行或智能引号。");
  return "'" + value.replaceAll("'", "''") + "'";
}

export function registryCommand(root, method, path, id = "") {
  if (!["import-skill", "register", "replace"].includes(method)) throw new Error("操作无效");
  if (id && !/^[a-z][a-z0-9-]{0,79}$/.test(id)) throw new Error("标识请以小写字母开头，只用小写字母、数字或短横线。");
  if (!/^(?:[A-Za-z]:[\\/]|\\\\|\/)/.test(path)) throw new Error("请输入绝对路径");
  return ["python", quote(filePath(root, "scripts/registry.py")),
    method === "import-skill" ? method : "register", quote(path),
    method === "import-skill" && id ? "--id " + id : "",
    method === "replace" ? "--replace" : ""].filter(Boolean).join(" ");
}

export function matching(cards, query, type, purpose) {
  const words = query.toLowerCase().trim().split(/\s+/);
  return cards.filter(card => {
    if ((type && type !== card.type) || (purpose && purpose !== card.category)) return false;
    const index = [card.name, card.id, card.description, card.category, typeLabel(card.type),
      ...list(card.tags), ...list(card.actions).flatMap(a => [a.label, a.description])]
      .join(" ").toLowerCase();
    return words.every(word => index.includes(word));
  });
}

function node(tag, text, cls) {
  const item = document.createElement(tag);
  if (text != null) item.textContent = text;
  if (cls) item.className = cls;
  return item;
}

function button(label, click, cls) {
  const el = node("button", label, cls);
  el.type = "button";
  el.addEventListener("click", click);
  return el;
}

function select(label, entries) {
  const el = node("select");
  el.setAttribute("aria-label", label);
  if (label) el.add(new Option(label, ""));
  for (const [id, name] of entries) el.add(new Option(name, id));
  return el;
}

export function mountCards(host, read, attach) {
  const shadow = host.shadowRoot || host.attachShadow({ mode: "open" });
  const style = node("style", `
    :host { display:block; color:inherit; font:14px/1.55 system-ui,sans-serif; --line:color-mix(in srgb,currentColor 18%,transparent); --accent:light-dark(#14645e,#67dace) }
    * { box-sizing:border-box; overflow-wrap:anywhere }
    h2,h3,p { margin:0 } h2 { font-size:20px } h3 { font-size:16px; font-weight:650 }
    small, p { opacity:.79 } small { font-size:12px } p { margin:5px 0 }
    .row, .tools { display:flex; gap:6px; align-items:center; flex-wrap:wrap }
    .row > :first-child { flex:1 1 125px } .tools { margin:8px 0 0 }
    input,button,select,textarea { background:transparent; color:inherit; font:inherit; border-radius:7px; border:1px solid var(--line); padding:5px 9px; min-width:0; max-width:100% }
    option { background:Canvas; color:CanvasText }
    button, summary, select { cursor:pointer; font-size:13px }
    input[type=search] { flex:2 1 170px } select { flex:1 1 100px }
    .ref { cursor:grab; font-weight:600; border-color:var(--accent); color:var(--accent) }
    button:hover, button:focus-visible, summary:hover { background:color-mix(in srgb,currentColor 9%,transparent) }
    article, .manage { border:1px solid var(--line); border-radius:11px; padding:12px }
    .manage { margin:10px 0 } .manage .tools { margin:8px 0 }
    .manage input { flex:3 1 180px }
    textarea { resize:vertical; width:100%; min-height:88px }
    .grid { display:grid; gap:10px; grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr)); align-items:start }
    .tag { color:var(--accent); font-weight:600; font-size:12px }
    .path { display:block; margin:8px 0 0; user-select:text; font-size:12px }
    .action, article details { padding-top:8px; margin-top:10px; border-top:1px solid var(--line) }
    output { display:block; font-size:13px; margin:7px 0; color:var(--accent) }
  `);
  const heading = node("div", null, "row");
  const notice = node("output");
  notice.setAttribute("aria-live", "polite");
  const manual = node("textarea");
  manual.setAttribute("aria-label", "请手动复制");
  manual.readOnly = true;
  manual.hidden = true;
  const controls = node("div", null, "tools");
  const management = node("details", null, "manage");
  const grid = node("section", null, "grid");
  const search = node("input");
  search.type = "search";
  search.placeholder = "搜索技能、用途或子动作";
  search.setAttribute("aria-label", search.placeholder);
  let root, sequence = 0;

  async function copy(value) {
    try {
      await navigator.clipboard.writeText(value);
      manual.hidden = true;
      notice.textContent = "已复制";
    } catch {
      manual.hidden = false;
      manual.value = value;
      manual.focus();
      manual.select();
      notice.textContent = "当前窗口限制剪贴板，请按 Ctrl+C 或 ⌘C 复制。";
    }
    notice.scrollIntoView({ block: "nearest" });
  }

  function actions(card, action) {
    const group = node("div", null, "tools");
    const text = reference(root, card, action);
    const drag = button("拖拽 / 复制引用", () => copy(text), "ref");
    drag.title = text;
    drag.draggable = true;
    drag.addEventListener("dragstart", event => {
      event.dataTransfer.effectAllowed = "copy";
      event.dataTransfer.setData("text/plain", text);
    });
    group.append(drag);
    if (attach) group.append(button("附到对话", async () => {
      try {
        await attach(text);
        notice.textContent = "已附到对话上下文";
        notice.scrollIntoView({ block: "nearest" });
      } catch { await copy(text); }
    }));
    if (!action && card.path) group.append(button("复制路径", () => copy(filePath(root, card.path))));
    return group;
  }

  function renderCard(card) {
    const item = node("article");
    item.append(node("div", [typeLabel(card.type), card.category].filter(Boolean).join("  /  "), "tag"),
      node("h3", card.name || card.id), node("p", card.description), actions(card));
    const more = node("details");
    const children = list(card.actions);
    more.append(node("summary", children.length ? "展开 " + children.length + " 个子动作与路径" : "路径与详情"));
    more.append(node("code", card.id, "path"));
    if (card.path) more.append(node("code", filePath(root, card.path), "path"));
    if (card.entrypoints?.human) more.append(node("p", card.entrypoints.human));
    if (typeof card.source_id === "string" && /^[a-z0-9][a-z0-9._-]*$/i.test(card.source_id)) {
      more.append(button("复制获取源码命令", () => {
        try { copy("python " + quote(filePath(root, "scripts/workstation.py")) + " fetch " + card.source_id); }
        catch (error) { notice.textContent = error.message; }
      }));
    }
    more.append(button("复制卡片 JSON", () => copy(JSON.stringify(card, null, 2))));
    for (const action of children) {
      const part = node("section", null, "action");
      part.append(node("strong", action.label || action.id), node("p", action.description || action.prompt));
      if (list(action.command).length) part.append(node("code", JSON.stringify(action.command), "path"));
      part.append(actions(card, action));
      more.append(part);
    }
    item.append(more);
    return item;
  }

  function renderManagement() {
    const form = node("div", null, "tools");
    const mode = select("", [["import-skill","导入 Skill 目录"],["register","添加卡片 JSON"],["replace","更新卡片 JSON"]]);
    mode.setAttribute("aria-label", "操作");
    const path = node("input");
    path.placeholder = "本机目录或 JSON 文件绝对路径";
    path.setAttribute("aria-label", path.placeholder);
    const id = node("input");
    id.placeholder = "可选标识，如 pp-notes";
    id.setAttribute("aria-label", id.placeholder);
    mode.onchange = () => { id.hidden = mode.value !== "import-skill"; };
    form.append(mode, path, id, button("复制 PowerShell 命令", () => {
      try { copy(registryCommand(root, mode.value, path.value.trim(), id.hidden ? "" : id.value.trim())); }
      catch (error) { notice.textContent = error.message; }
    }));
    management.replaceChildren(node("summary", "添加与更新"), form,
      node("small", "更新时先展开卡片，复制 JSON 到本地文件并修改。请核对命令，在 PowerShell 执行后刷新。"),
      node("code", filePath(root, "catalogs/capabilities.json"), "path"));
  }

  async function refresh() {
    const serial = ++sequence;
    manual.hidden = true;
    notice.textContent = "正在读取本机能力库…";
    try {
      const response = await read();
      if (serial !== sequence) return;
      const cards = response.catalog?.capabilities;
      if (response.catalog?.schema_version !== 1 || !Array.isArray(cards)) throw new Error("目录格式无效，请检查 schema_version 与 capabilities。");
      root = response.root;
      const values = key => [...new Set(cards.map(c => c[key]).filter(Boolean))];
      const type = select("全部类型", values("type").map(key => [key, typeLabel(key)]));
      const purpose = select("全部用途", values("category").map(key => [key, key]));
      const render = () => {
        const hits = matching(cards, search.value, type.value, purpose.value);
        notice.textContent = "找到 " + hits.length + " / " + cards.length + " 项";
        grid.replaceChildren(...hits.map(renderCard));
      };
      controls.replaceChildren(search, type, purpose);
      search.oninput = type.onchange = purpose.onchange = render;
      renderManagement();
      render();
    } catch (error) {
      if (serial !== sequence) return;
      controls.replaceChildren();
      grid.replaceChildren();
      management.replaceChildren();
      notice.textContent = "无法读取能力库。请检查工作站路径并运行 pp validate。" + String(error);
    }
  }

  heading.append(node("h2", "个人能力库"), button("刷新", refresh));
  shadow.replaceChildren(style, heading, node("small", "将引用拖到输入框。若宿主不接收文本，请点击复制再粘贴。"),
    controls, management, notice, manual, grid);
  refresh();
  return () => { ++sequence; shadow.replaceChildren(); };
}
