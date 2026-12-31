// Modified for the Windows workstation edition. See NOTICE.md.
// Read external AG customizations without passing them to HK delete/toggle/sync.
// The manifests and project folders remain authoritative. A file only proves
// discovery, never successful authentication or loading into a conversation.
use crate::commands::AppState;
use serde_json::{Value, json};
use std::{
    collections::HashSet,
    fs,
    path::{Component, Path, PathBuf},
};
fn read_json(path: &Path) -> Value {
    fs::read_to_string(path)
        .ok()
        .and_then(|s| serde_json::from_str(s.trim_start_matches('\u{feff}')).ok())
        .unwrap_or(Value::Null)
}
fn listed(list: &Value, name: &str, relative: &str) -> bool {
    list.as_array().is_some_and(|a| {
        a.iter()
            .filter_map(Value::as_str)
            .any(|v| v == name || v.replace('\\', "/") == relative)
    })
}
fn children(root: &Path) -> Vec<PathBuf> {
    let mut paths: Vec<_> = fs::read_dir(root)
        .into_iter()
        .flatten()
        .flatten()
        .map(|e| e.path())
        .collect();
    paths.sort();
    paths
}
fn plugin_file(dir: &Path) -> Option<PathBuf> {
    [
        "plugin.json",
        ".antigravity-plugin/plugin.json",
        ".gemini-plugin/plugin.json",
    ]
    .iter()
    .map(|f| dir.join(f))
    .find(|p| p.is_file())
}
fn expand(base: &Path, raw: &str, home: &Path) -> PathBuf {
    if let Some(rest) = raw.strip_prefix("~/").or_else(|| raw.strip_prefix("~\\")) {
        home.join(rest)
    } else {
        base.join(raw)
    }
}
fn within_scope(path: &Path, project: Option<&str>) -> bool {
    let Ok(real) = fs::canonicalize(path) else {
        return false;
    };
    if real
        .to_string_lossy()
        .to_lowercase()
        .trim_start_matches(r"\\?\")
        .starts_with(r"d:\k70 pro")
    {
        return false;
    }
    project.is_none_or(|root| fs::canonicalize(root).is_ok_and(|base| real.starts_with(base)))
}
// Keep inherited filters along the path. A workstation installation adds
// a separate manifest so it never replaces unrelated user entries.
struct Manifests<'a> {
    home: &'a Path,
    project: Option<&'a str>,
    depth: usize,
    count: usize,
    paths: HashSet<PathBuf>,
    items: Vec<(PathBuf, Vec<Value>)>,
}
impl Manifests<'_> {
    fn read(&mut self, file: &Path, filters: &[Value]) {
        if self.depth >= 8 || self.count >= 128 || !within_scope(file, self.project) {
            return;
        }
        let Ok(real) = fs::canonicalize(file) else {
            return;
        };
        if !self.paths.insert(real.clone()) {
            return;
        }
        self.count += 1;
        self.depth += 1;
        let doc = read_json(file);
        let folder = file.parent().unwrap_or(file);
        let base = if folder.file_name().is_some_and(|p| p == ".agents") {
            folder.parent().unwrap_or(folder)
        } else {
            folder
        };
        for key in ["entries", "inherits"] {
            for entry in doc[key].as_array().into_iter().flatten() {
                let Some(raw) = entry["path"].as_str().filter(|s| !s.trim().is_empty()) else {
                    continue;
                };
                let path = expand(base, raw, self.home);
                let mut inherited = filters.to_vec();
                inherited.push(json!({"exclude":doc["exclude"]}));
                inherited.push(entry.clone());
                if key == "inherits" {
                    if self.project.is_none()
                        && !Path::new(raw).is_absolute()
                        && !raw.starts_with("~/")
                        && !raw.starts_with("~\\")
                    {
                        continue;
                    }
                    self.read(&path, &inherited);
                } else {
                    self.items.push((path, inherited));
                }
            }
        }
        self.depth -= 1;
        self.paths.remove(&real);
    }
}

fn collect(config: &Path, scope: Option<&str>, home: &Path, rows: &mut Vec<Value>) {
    let mut seen = HashSet::new();
    for kind in ["plugin", "skill"] {
        let file = config.join(format!("{kind}s.json"));
        let mut list = Manifests {
            home,
            project: scope,
            depth: 0,
            count: 0,
            paths: HashSet::new(),
            items: Vec::new(),
        };
        list.read(&file, &[]);
        if kind == "plugin" {
            list.items
                .push((config.join("plugins"), vec![read_json(&file)]));
        }
        for (base, filters) in list.items {
            if base == home || base.parent().is_none() || !within_scope(&base, scope) {
                continue;
            }
            if base.is_file()
                && !matches!(
                    base.file_name().and_then(|s| s.to_str()),
                    Some("SKILL.md" | "plugin.json")
                )
            {
                continue;
            }
            let base = if base.is_file() {
                base.parent().unwrap_or(&base).to_path_buf()
            } else {
                base
            };
            let Ok(real_base) = fs::canonicalize(&base) else {
                continue;
            };
            let direct = if kind == "plugin" {
                plugin_file(&base).is_some()
            } else {
                base.join("SKILL.md").is_file()
            };
            let mut dirs = if direct {
                vec![base.clone()]
            } else {
                children(&base)
            };
            for includes in filters.iter().filter_map(|e| e["include_only"].as_array()) {
                for text in includes.iter().filter_map(Value::as_str) {
                    if Path::new(text)
                        .components()
                        .all(|c| matches!(c, Component::Normal(_)))
                    {
                        dirs.push(base.join(text));
                    }
                }
            }
            for dir in dirs {
                let name = dir.file_name().and_then(|s| s.to_str()).unwrap_or_default();
                let rel = dir
                    .strip_prefix(&base)
                    .unwrap_or(&dir)
                    .to_string_lossy()
                    .replace('\\', "/");
                let rel = if rel.is_empty() { "." } else { &rel };
                if name.starts_with('.') || !dir.is_dir() {
                    continue;
                }
                let Ok(real_dir) = fs::canonicalize(&dir) else {
                    continue;
                };
                if !real_dir.starts_with(&real_base) {
                    continue;
                }
                let allowed = |candidate: &Path| {
                    fs::canonicalize(candidate).is_ok_and(|real| real.starts_with(&real_dir))
                };
                let (path, label, description, source, version) = if kind == "plugin" {
                    let Some(path) = plugin_file(&dir) else {
                        continue;
                    };
                    if !allowed(&path) {
                        continue;
                    }
                    let meta = read_json(&path);
                    let Some(label) = meta["name"].as_str() else {
                        continue;
                    };
                    let source = meta["homepage"]
                        .as_str()
                        .filter(|x| x.starts_with("https://github.com/"))
                        .unwrap_or("");
                    (
                        path,
                        label.to_string(),
                        meta["description"].as_str().unwrap_or_default().to_string(),
                        source.to_string(),
                        meta["version"].as_str().unwrap_or_default().to_string(),
                    )
                } else {
                    let path = dir.join("SKILL.md");
                    if !allowed(&path) {
                        continue;
                    }
                    let Ok(content) = fs::read_to_string(&path) else {
                        continue;
                    };
                    let Some((label, desc, _)) =
                        hk_core::scanner::parse_skill_frontmatter(&content)
                    else {
                        continue;
                    };
                    let desc = if matches!(desc.as_str(), ">" | ">-" | "|" | "|-") {
                        String::new()
                    } else {
                        desc
                    };
                    (path, label, desc, String::new(), String::new())
                };
                let matches_filter =
                    |list: &Value| listed(list, name, rel) || listed(list, &label, rel);
                if filters.iter().any(|e| {
                    matches_filter(&e["exclude"])
                        || (e["include_only"].is_array() && !matches_filter(&e["include_only"]))
                }) {
                    continue;
                }
                if !seen.insert(fs::canonicalize(&path).unwrap_or_else(|_| path.clone())) {
                    continue;
                }
                let hint = if kind == "plugin" {
                    "用 /plugin 管理启用和授权"
                } else {
                    "仅引用原文件。用 / 检查当前会话"
                };
                rows.push(json!({"id":format!("{}:{}",kind,path.display()),"name":label,"title":if kind=="plugin"{"插件包"}else{"外部技能"},"type":kind,"scope":scope,"path":path,"purpose":"Antigravity","source":source,"access":format!("{hint} · {version} {description}")}));
            }
        }
    }
    if let Some(project) = scope {
        for file in children(&Path::new(project).join("scripts/workflows")) {
            if file.extension().and_then(|s| s.to_str()) != Some("py") || !file.is_file() {
                continue;
            }
            let name = file
                .file_name()
                .and_then(|x| x.to_str())
                .unwrap_or_default();
            if !name
                .chars()
                .all(|c| c.is_alphanumeric() || " .-_".contains(c))
            {
                continue;
            }
            rows.push(json!({"id":format!("workflow:{}",file.display()),"name":name,"title":"运行项目脚本","type":"工作流","scope":project,"path":file,"purpose":"软件开发","access":"复制到所属项目的输入框，审核脚本后再运行","source":"https://antigravity.google/docs/dynamic-workflows/","command":format!("/run-workflow Run \"scripts/workflows/{name}\"")}));
        }
    }
}
#[tauri::command]
pub async fn antigravity_references(
    state: tauri::State<'_, AppState>,
) -> Result<Vec<Value>, String> {
    let projects = state.store.lock().list_project_tuples();
    tauri::async_runtime::spawn_blocking(move || {
        let home = hk_core::home_dir();
        let mut rows = vec![];
        collect(&home.join(".gemini/config"), None, &home, &mut rows);
        for (_, project) in projects {
            collect(
                &Path::new(&project).join(".agents"),
                Some(&project),
                &home,
                &mut rows,
            );
        }
        rows
    })
    .await
    .map_err(|e| e.to_string())
}
// The panel passes back the registered row id, never a free-form file
// parameter. Re-scan now to respect removals or changed manifest filters.
fn read_skill(rows: &[Value], id: &str) -> Result<String, String> {
    let path = rows.iter()
        .find(|row| row["id"] == id && row["type"] == "skill")
        .and_then(|row| row["path"].as_str())
        .map(Path::new)
        .ok_or("原文件已取消登记，请刷新")?;
    let meta = fs::symlink_metadata(path).map_err(|e| e.to_string())?;
    if !meta.is_file() || meta.len() > 1_048_576 ||
        path.file_name().and_then(|s| s.to_str()) != Some("SKILL.md") {
        return Err("无法预览链接或超过 1 MB 的文件，请定位原文件查看".into());
    }
    fs::read_to_string(path).map_err(|e| e.to_string())
}

#[tauri::command]
pub async fn preview_antigravity_skill(
    state: tauri::State<'_, AppState>,
    id: String,
) -> Result<String, String> {
    let rows = antigravity_references(state).await?;
    tauri::async_runtime::spawn_blocking(move || read_skill(&rows, &id))
        .await
        .map_err(|e| e.to_string())?
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn external_skills_are_not_copied_and_include_only_is_respected() {
        let temp = tempfile::tempdir().unwrap();
        let root = temp.path();
        let cfg = root.join(".gemini/config");
        fs::create_dir_all(&cfg).unwrap();
        for s in ["first", "nested/selected", "omitted"] {
            let dir = root.join("skills").join(s);
            fs::create_dir_all(&dir).unwrap();
            fs::write(
                dir.join("SKILL.md"),
                format!(
                    "---\nname: {}\ndescription: test\n---\nbody\n",
                    s.split('/').next_back().unwrap()
                ),
            )
            .unwrap();
        }
        let doc = json!({"entries":[{"path":root.join("skills"),"include_only":["nested/selected","first"]}],"exclude":["first"]});
        fs::write(cfg.join("skills.json"), doc.to_string()).unwrap();
        let mut rows = vec![];
        collect(&cfg, None, root, &mut rows);
        assert_eq!(rows.len(), 1);
        assert_eq!(rows[0]["name"], "selected");
        let id = rows[0]["id"].as_str().unwrap();
        assert!(read_skill(&rows, id).unwrap().contains("name: selected"));
        assert!(read_skill(&rows, "skill:unknown").is_err());
        assert!(!cfg.join("skills").exists());
        fs::write(
            root.join("skills/SKILL.md"),
            "---\nname: collection\ndescription: suite\n---\nbody\n",
        )
        .unwrap();
        let doc = json!({"entries":[{"path":root.join("skills"),"include_only":[".","nested/selected"]}]});
        fs::write(cfg.join("skills.json"), doc.to_string()).unwrap();
        rows.clear();
        collect(&cfg, None, root, &mut rows);
        assert_eq!(rows.len(), 2);
        let inherited = root.join("antigravity.json");
        fs::write(&inherited,json!({"entries":[{"path":root.join("skills/first")},{"path":root.join("skills/nested/selected")}]}).to_string()).unwrap();
        let doc = json!({"inherits":[{"path":inherited,"exclude":["first"]},{"path":cfg.join("skills.json")}]});
        fs::write(cfg.join("skills.json"), doc.to_string()).unwrap();
        rows.clear();
        collect(&cfg, None, root, &mut rows);
        assert_eq!(rows.len(), 1);
        assert_eq!(rows[0]["name"], "selected");
    }
}
