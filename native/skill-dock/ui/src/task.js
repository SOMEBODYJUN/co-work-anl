// Only produce a candidate command. The host's /skills list is authoritative.
import terms from "../../../HarnessKit/src/lib/labels.json" with { type: "json" };
const reserved = new Set(("help about auth clear compact commands config context copy cost debug doctor editor exit feedback history init login logout mcp memory model models permissions plugin plugins quit resume run-workflow settings skill skills status stop tools usage version agy-customizations antigravity-guide automation boost browser btw goal grill-me learn plan schedule swarm teamwork theme").split(" "));
export function alias(name) {
  return Object.hasOwn(terms, name) ? terms[name] : [];
}
export function available(skills) {
  const names = new Map();
  for (const s of skills) if (s.enabled !== false) {
    const key = String(s.name || "").toLowerCase();
    names.set(key,(names.get(key) || 0) + 1);
  }
  return new Map(skills.map((s) => [s.skillMdPath,
    s.enabled === false ? "已停用" :
    s.slashDisabled ? "禁用斜杠" :
    s.isBuiltin || reserved.has(String(s.name).toLowerCase()) ? "在宿主查看" :
    !s.slashCandidate || !/^[a-z0-9][a-z0-9-]{0,63}$/.test(s.name) ? "需核对命令" :
    names.get(s.name) > 1 ? "同名冲突" : ""
  ]));
}
