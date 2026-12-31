// Read Google Antigravity customization manifests without adding their contents
// to the mutable Skill Dock library or copying a skill into a project.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import lock from "../../../delivery/professional.json" with {type:"json"};
import {createHash} from "node:crypto";

// Version attribution requires both the selected directory and the exact
// installed SKILL.md digest. A same-name private skill inherits no provenance.
export function origin(file) {
  const parts = file.split(path.sep);
  const pos = parts.lastIndexOf("upstream");
  if (pos < 0) return null;
  const source = lock.sources.find((x) => x.id === parts[pos+1]);
  const rel = parts.slice(pos+2,-1).join("/") || ".";
  const selected = source?.skills.find((s) => s.selected && s.path === rel);
  if (!selected) return null;
  try {
    const sha = createHash("sha256").update(fs.readFileSync(file)).digest("hex");
    return {title:source.title, repo:source.repo, commit:source.commit,
      verified:sha === selected.sha256};
  } catch { return null; }
}


const names = (x) => Array.isArray(x) ? x.filter((s) => typeof s === "string").map((s) => s.replaceAll("\\", "/").replace(/^\.\//, "")) : [];
const matches = (list, item) => names(list).some((n) => n === item.name || n === item.rel || n === path.basename(item.dir));
const passes = (filter, item) => !matches(filter.exclude, item) &&
  (filter.include_only === undefined || matches(filter.include_only, item));
function exists(file) {
  try { return fs.statSync(file).isFile(); } catch { return false; }
}
export function pluginManifest(root) {
  return ["plugin.json", ".antigravity-plugin/plugin.json", ".gemini-plugin/plugin.json"]
    .map((p) => path.join(root, p)).find(exists);
}
function read(file) {
  try { return JSON.parse(fs.readFileSync(file, "utf8").replace(/^\uFEFF/, "")); } catch { return null; }
}
function safeChild(root, candidate) {
  const rel = path.relative(root, candidate);
  return rel !== ".." && !rel.startsWith(".." + path.sep) && !path.isAbsolute(rel);
}
function resolve(base, p) {
  if (typeof p !== "string" || !p.trim() || p.includes("\0")) return null;
  const abs = path.resolve(base, p.replace(/^~(?=[/\\]|$)/, () => os.homedir()));
  if (!path.dirname(abs) || path.dirname(abs) === abs || abs === os.homedir()) return null;
  return abs;
}
export function discover(file, kind, parseSkill, project = null) {
  const marker = kind === "plugin" ? pluginManifest : (dir) => {
    const md = path.join(dir, "SKILL.md");
    return exists(md) ? md : null;
  };
  const seen = new Set(), found = [], excluded = new Set();
  const active = new Set();
  let budget = 128;
  function visit(manifest, filters = [], depth = 0) {
    if (!manifest || active.has(manifest) || --budget < 0 || depth > 8 || !path.isAbsolute(manifest) || !exists(manifest)) return;
    const doc = read(manifest);
    if (!doc || typeof doc !== "object") return;
    if (project && !safeChild(fs.realpathSync(project), fs.realpathSync(manifest))) return;
    active.add(manifest);
    if (depth === 0) for (const x of names(doc.exclude)) excluded.add(x);
    const root = path.dirname(manifest);
    const base = path.basename(root) === ".agents" ? path.dirname(root) : root;
    for (const ref of Array.isArray(doc.inherits) ? doc.inherits : []) {
      if (typeof ref?.path !== "string" || (!project && !path.isAbsolute(ref.path) && !/^~[/\\]/.test(ref.path))) continue;
      const child = resolve(base, ref.path);
      if (child && (!project || safeChild(project, child))) visit(child, [...filters, doc, ref], depth + 1);
    }
    active.delete(manifest);
    for (const e of Array.isArray(doc.entries) ? doc.entries : []) {
      const abs = resolve(base, e?.path);
      if (!abs) continue;
      try {
        // A repository must not direct this panel to index unrelated personal files.
        if (project && !safeChild(fs.realpathSync(project), fs.realpathSync(abs))) continue;
        const folder = exists(abs) ? path.dirname(abs) : abs;
        const direct = marker(folder);
        if (exists(abs) && direct !== abs) continue;
        const candidates = new Set(direct ? [folder] : []);
        if (!direct || Array.isArray(e.include_only)) {
          for (const dir of fs.readdirSync(folder, {withFileTypes:true})) {
            if (dir.isDirectory() && !dir.name.startsWith(".")) candidates.add(path.join(folder, dir.name));
          }
          for (const child of names(e.include_only)) {
            if (!child || path.isAbsolute(child) || child.split("/").includes("..")) continue;
            candidates.add(path.join(folder, child));
          }
        }
        const realRoot = fs.realpathSync(folder);
        for (const dir of candidates) {
          const target = marker(dir);
          if (!target) continue;
          const real = fs.realpathSync(target);
          if (!safeChild(realRoot, real) || seen.has(real)) continue;
          const info = kind === "plugin" ? read(target) : parseSkill(target);
          if (!info?.name) continue;
          const item = {dir, name:info.name, info, rel:path.relative(folder,dir).split(path.sep).join("/") || "."};
          if (![e,doc,...filters].every((filter) => passes(filter, item))) continue;
          seen.add(real);
          found.push(item);
        }
      } catch { /* Missing or unreadable entry. Other manifest entries remain independent. */ }
    }
  }
  visit(file);
  return { found, excluded };
}
