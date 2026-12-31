// Modified for the Windows workstation edition. See NOTICE.md.
// Read external AG customizations without passing them to HK delete/toggle/sync.
// The manifests and project folders remain authoritative. A file only proves
// discovery, never successful authentication or loading into a conversation.
use serde_json::{json, Value};
use std::{fs, path::{Path, PathBuf, Component},collections::HashSet};
use crate::commands::AppState;
fn read_json(path:&Path) -> Value {
    fs::read_to_string(path).ok().and_then(|s|serde_json::from_str(s.trim_start_matches('\u{feff}')).ok()).unwrap_or(Value::Null)
}
fn listed(list:&Value,name:&str,relative:&str)->bool{
    list.as_array().is_some_and(|a|a.iter().filter_map(Value::as_str).any(|v|v==name||v.replace('\\',"/")==relative))
}
fn children(root:&Path)->Vec<PathBuf>{
    let mut paths:Vec<_>=fs::read_dir(root).into_iter().flatten().flatten().map(|e|e.path()).collect();
    paths.sort(); paths
}
fn plugin_file(dir:&Path)->Option<PathBuf>{
    ["plugin.json",".antigravity-plugin/plugin.json",".gemini-plugin/plugin.json"].iter()
        .map(|f|dir.join(f)).find(|p|p.is_file())
}
fn collect(config:&Path,scope:Option<&str>,home:&Path,rows:&mut Vec<Value>) {
    let mut seen=HashSet::new();
    for kind in ["plugin","skill"] {
        let file=config.join(format!("{kind}s.json"));
        let doc=read_json(&file);
        let mut entries=doc["entries"].as_array().cloned().unwrap_or_default();
        if kind=="plugin"{entries.push(json!({"path":config.join("plugins")}));}
        for e in entries {
            let Some(p)=e["path"].as_str() else {continue};
            let base=if let Some(rel)=p.strip_prefix("~/").or_else(||p.strip_prefix("~\\")){
                home.join(rel)
            }else if let Some(project)=scope {Path::new(project).join(p)}else{config.join(p)};
            if base==home || base.parent().is_none() || base.to_string_lossy().to_lowercase().starts_with(r"d:\k70 pro"){continue}
            let base=if base.is_file(){base.parent().unwrap_or(&base).to_path_buf()}else{base};
            let direct=if kind=="plugin"{plugin_file(&base).is_some()}else{base.join("SKILL.md").is_file()};
            let mut dirs=if direct{vec![base.clone()]}else{children(&base)};
            if !direct && let Some(includes)=e["include_only"].as_array(){
                for text in includes.iter().filter_map(Value::as_str){
                    if Path::new(text).components().all(|c|matches!(c,Component::Normal(_))) {dirs.push(base.join(text));}
                }
            }
            for dir in dirs {
                let name=dir.file_name().and_then(|s|s.to_str()).unwrap_or_default();
                let rel=dir.strip_prefix(&base).unwrap_or(&dir).to_string_lossy().replace('\\',"/");
                if name.starts_with('.') || !dir.is_dir() || listed(&doc["exclude"],name,&rel) ||
                    listed(&e["exclude"],name,&rel) || (e["include_only"].is_array()&&!listed(&e["include_only"],name,&rel)){continue}
                let (path,label,description,source,version)=if kind=="plugin" {
                    let Some(path)=plugin_file(&dir) else{continue};
                    let meta=read_json(&path);
                    let Some(label)=meta["name"].as_str() else{continue};
                    let source=meta["homepage"].as_str().filter(|x|x.starts_with("https://github.com/")).unwrap_or("");
                    (path,label.to_string(),meta["description"].as_str().unwrap_or_default().to_string(),source.to_string(),meta["version"].as_str().unwrap_or_default().to_string())
                }else{
                    let path=dir.join("SKILL.md");
                    let Ok(content)=fs::read_to_string(&path) else{continue};
                    let Some((label,desc,_))=hk_core::scanner::parse_skill_frontmatter(&content) else{continue};
                    (path,label,desc,String::new(),String::new())
                };
                if !seen.insert(fs::canonicalize(&path).unwrap_or_else(|_|path.clone())){continue}
                let hint=if kind=="plugin"{"用 /plugin 管理启用和授权"}else{"仅引用原文件。用 / 检查当前会话"};
                rows.push(json!({"id":format!("{}:{}",kind,path.display()),"name":label,"title":if kind=="plugin"{"插件包"}else{"外部技能"},"type":kind,"scope":scope,"path":path,"purpose":"Antigravity","source":source,"access":format!("{hint} · {version} {description}")}));
            }
        }
    }
    if let Some(project)=scope {
        for file in children(&Path::new(project).join("scripts/workflows")){
            if file.extension().and_then(|s|s.to_str())!=Some("py") || !file.is_file(){continue}
            let name=file.file_name().and_then(|x|x.to_str()).unwrap_or_default();
            if !name.chars().all(|c|c.is_alphanumeric()||" .-_".contains(c)){continue}
            rows.push(json!({"id":format!("workflow:{}",file.display()),"name":name,"title":"运行项目脚本","type":"工作流","scope":project,"path":file,"purpose":"软件开发","access":"复制到所属项目的输入框，审核脚本后再运行","source":"https://antigravity.google/docs/dynamic-workflows/","command":format!("/run-workflow Run \"scripts/workflows/{name}\"")}));
        }
    }
}
#[tauri::command]
pub async fn antigravity_references(state:tauri::State<'_,AppState>)->Result<Vec<Value>,String>{
    let projects=state.store.lock().list_project_tuples();
    tauri::async_runtime::spawn_blocking(move||{
        let home=hk_core::home_dir();
        let mut rows=vec![];
        collect(&home.join(".gemini/config"),None,&home,&mut rows);
        for (_,project) in projects{
            collect(&Path::new(&project).join(".agents"),Some(&project),&home,&mut rows);
        }
        rows
    }).await.map_err(|e|e.to_string())
}
#[cfg(test)]
mod tests{
    use super::*;
    #[test]
    fn external_skills_are_not_copied_and_include_only_is_respected(){
        let temp=tempfile::tempdir().unwrap(); let root=temp.path();
        let cfg=root.join(".gemini/config");fs::create_dir_all(&cfg).unwrap();
        for s in ["first","nested/selected","omitted"]{
            let dir=root.join("skills").join(s);fs::create_dir_all(&dir).unwrap();
            fs::write(dir.join("SKILL.md"),format!("---\nname: {}\ndescription: test\n---\nbody\n",s.split('/').next_back().unwrap())).unwrap();
        }
        let doc=json!({"entries":[{"path":root.join("skills"),"include_only":["nested/selected","first"]}],"exclude":["first"]});
        fs::write(cfg.join("skills.json"),doc.to_string()).unwrap();
        let mut rows=vec![];collect(&cfg,None,root,&mut rows);
        assert_eq!(rows.len(),1);assert_eq!(rows[0]["name"],"selected");
        assert!(!cfg.join("skills").exists());
    }
}
