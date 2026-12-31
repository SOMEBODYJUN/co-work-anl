// Modified for the Windows workstation edition. See NOTICE.md.
// Windows launcher for the local workstation edition. The webview sends only a
// fixed ID and verb. It never supplies an executable, script, URL or arguments.
use serde::{Deserialize, Serialize};
use std::{
    collections::BTreeMap,
    fs,
    path::{Path, PathBuf},
};

#[derive(Clone, Debug, Deserialize, Serialize, Default)]
pub struct Installed {
    path: String,
    #[serde(default)]
    version: String,
    #[serde(skip_deserializing)]
    ready: bool,
}
type Inventory = BTreeMap<String, Installed>;
const STATIONS: &[&str] = &[
    "monica",
    "bookkeeping",
    "trendradar",
    "ocr",
    "pygwalker",
    "art",
    "pdf4qt",
    "officecli",
    "pandoc",
    "colab",
];

fn expected(id: &str) -> Option<&'static str> {
    Some(match id {
        "gopeed" => "gopeed.exe",
        "scrcpy" => "scrcpy.exe",
        "localsend" => "localsend_app.exe",
        "syncclipboard" => "SyncClipboard.exe",
        "everything" => "Everything.exe",
        "es" => "es.exe",
        "obsidian" => "Obsidian.exe",
        "ripgrep" => "rg.exe",
        "rclone" => "rclone.exe",
        _ if STATIONS.contains(&id) => "launch.ps1",
        _ => return None,
    })
}
fn valid_id(id: &str, value: &str) -> bool {
    if id == "hermes" {
        return value
            .strip_prefix(r"shell:AppsFolder\NousResearch.HermesBundled_")
            .and_then(|s| s.strip_suffix("!HermesBundled"))
            .is_some_and(|issuer| {
                issuer.len() == 13 && issuer.bytes().all(|c| c.is_ascii_alphanumeric())
            });
    }
    let Some(name) = expected(id) else {
        return false;
    };
    let path = Path::new(value);
    if !path.is_absolute()
        || value.starts_with(r"\\")
        || value.contains(['\n', '\r', '\0'])
        || !path
            .file_name()
            .is_some_and(|s| s.to_string_lossy().eq_ignore_ascii_case(name))
        || !path.is_file()
    {
        return false;
    }
    if STATIONS.contains(&id)
        && !path
            .parent()
            .and_then(Path::file_name)
            .is_some_and(|s| s.to_string_lossy().eq_ignore_ascii_case("scripts"))
    {
        return false;
    }
    true
}

#[tauri::command]
pub async fn tool_inventory() -> Result<Inventory, String> {
    let root = dirs::data_local_dir().ok_or("未找到本机应用数据目录")?;
    let file = root.join("PersonalProxy").join("launch.json");
    if !file.exists() {
        return Ok(Inventory::new());
    }
    let data = fs::read_to_string(file).map_err(|e| e.to_string())?;
    let mut items: Inventory =
        serde_json::from_str(data.trim_start_matches('\u{feff}')).map_err(|e| e.to_string())?;
    items.retain(|id, _| id == "hermes" || expected(id).is_some());
    for (id, item) in &mut items {
        item.ready = valid_id(id, &item.path);
    }
    Ok(items)
}

fn can_stop(id: &str) -> bool {
    matches!(
        id,
        "monica" | "bookkeeping" | "trendradar" | "ocr" | "pygwalker" | "art"
    )
}

#[tauri::command]
pub async fn launch_tool(id: String, action: String) -> Result<String, String> {
    let station = STATIONS.contains(&id.as_str());
    if id == "station" || (action != "open" && !(action == "stop" && can_stop(&id))) {
        return Err("不支持此操作".into());
    }
    let inventory = tool_inventory().await?;
    let entry = inventory
        .get(&id)
        .filter(|item| item.ready)
        .ok_or("请先通过装配入口检查安装位置")?;
    let target = entry.path.clone();
    tauri::async_runtime::spawn_blocking(move || run(&id, &target, &action, station))
        .await
        .map_err(|e| e.to_string())?
}
// Keep the user's Android SDK and the server it already runs. Override ADB
// only for this child, never change the system PATH or authorize a device.
fn existing_adb() -> Option<PathBuf> {
    let sdk = ["ANDROID_HOME", "ANDROID_SDK_ROOT"]
        .into_iter()
        .filter_map(std::env::var_os)
        .map(PathBuf::from)
        .chain(dirs::data_local_dir().map(|p| p.join("Android").join("Sdk")))
        .map(|p| p.join("platform-tools").join("adb.exe"));
    std::env::var_os("ADB")
        .map(PathBuf::from)
        .into_iter()
        .chain(sdk)
        .find(|path| {
            path.is_absolute()
                && !path.to_string_lossy().starts_with(r"\\")
                && path.file_name().is_some_and(|n| n.to_string_lossy().eq_ignore_ascii_case("adb.exe"))
                && path.is_file()
        })
}

fn run(id: &str, target: &str, action: &str, station: bool) -> Result<String, String> {
    let system = PathBuf::from(std::env::var_os("SystemRoot").ok_or("未找到 Windows 目录")?);
    if station {
        let mut cmd =
            hk_core::command(system.join(r"System32\WindowsPowerShell\v1.0\powershell.exe"));
        cmd.args([
            "-NoProfile",
            "-NonInteractive",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            target,
            "-Id",
            id,
            "-Action",
            action,
        ]);
        if ["officecli", "pandoc", "colab"].contains(&id) {
            let out = cmd.output().map_err(|e| e.to_string())?;
            if !out.status.success() {
                return Err("工具启动失败，请检查学习工作站装配".into());
            }
            let help = if out.stdout.is_empty() {
                out.stderr
            } else {
                out.stdout
            };
            if help.is_empty() {
                return Err("命令没有返回帮助内容，请检查学习工作站装配".into());
            }
            return Ok(String::from_utf8_lossy(&help).chars().take(80000).collect());
        }
        let status = cmd.status().map_err(|e| e.to_string())?;
        if !status.success() {
            return Err(format!("工作站操作失败，请检查装配结果（{}）", status));
        }
        return Ok(String::new());
    }
    if ["rclone", "es", "ripgrep"].contains(&id) {
        let arg = match id {
            "rclone" => "help",
            "es" => "-help",
            _ => "--help",
        };
        let out = hk_core::command(target)
            .arg(arg)
            .output()
            .map_err(|e| e.to_string())?;
        let data = if out.stdout.is_empty() {
            out.stderr
        } else {
            out.stdout
        };
        if data.is_empty() {
            return Err("程序没有返回命令帮助".into());
        }
        return Ok(String::from_utf8_lossy(&data).chars().take(80000).collect());
    }
    if id == "scrcpy" {
        // Preserve the official diagnostics when USB debugging is disabled,
        // permission is pending or no device is connected.
        let mut cmd = std::process::Command::new(target);
        cmd.arg("--pause-on-exit=if-error");
        if let Some(dir) = Path::new(target).parent() {
            cmd.current_dir(dir);
        }
        if let Some(adb) = existing_adb() {
            cmd.env("ADB", adb);
        }
        cmd.spawn().map_err(|e| e.to_string())?;
        return Ok(String::new());
    }
    if id == "hermes" {
        hk_core::command(system.join("explorer.exe"))
            .arg(target)
            .spawn()
            .map_err(|e| e.to_string())?;
    } else {
        let mut cmd = hk_core::command(target);
        if let Some(dir) = Path::new(target).parent() {
            cmd.current_dir(dir);
        }
        cmd.spawn().map_err(|e| e.to_string())?;
    }
    Ok(String::new())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn ids_and_resolved_executables_must_match() {
        let tmp = tempfile::tempdir().unwrap();
        let path = tmp.path().join("测试 入口").join("Gopeed.exe");
        fs::create_dir_all(path.parent().unwrap()).unwrap();
        fs::write(&path, b"").unwrap();
        let path = path.to_str().unwrap();
        assert!(valid_id("gopeed", path));
        assert!(!valid_id("scrcpy", path));
        let phone = tmp.path().join("手机 投屏").join("Scrcpy.EXE");
        fs::create_dir_all(phone.parent().unwrap()).unwrap();
        assert!(!valid_id("scrcpy", phone.to_str().unwrap()));
        fs::write(&phone, b"").unwrap();
        assert!(valid_id("scrcpy", phone.to_str().unwrap()));
        assert!(!can_stop("scrcpy"));
        assert!(!valid_id("syncclipboard", path));
        assert!(!valid_id("other", path));
        assert!(!valid_id("station", path));
        assert!(!valid_id("gopeed", "gopeed.exe"));
        let script = tmp.path().join("scripts").join("launch.ps1");
        fs::create_dir_all(script.parent().unwrap()).unwrap();
        fs::write(&script, b"").unwrap();
        let script = script.to_str().unwrap();
        assert!(valid_id("monica", script));
        assert!(valid_id("ocr", script) && can_stop("ocr"));
        assert!(!can_stop("pdf4qt") && !can_stop("officecli"));
        assert!(!can_stop("gopeed") && !can_stop("station"));
        assert!(!valid_id("station", script));
        assert!(!valid_id("bookkeeping", path));
        assert!(!valid_id("hermes", "shell:AppsFolder\\not-a-hermes-app"));
        assert!(valid_id(
            "hermes",
            r"shell:AppsFolder\NousResearch.HermesBundled_abcdefghijklm!HermesBundled"
        ));
    }
    #[cfg(windows)]
    #[test]
    fn windows_preserves_unicode_script_path_and_station_arguments() {
        // Exercise the real PowerShell transport and argument boundaries.
        // The separate portable-package smoke test runs the actual rg.exe.
        let tmp = tempfile::tempdir().unwrap();
        let script = tmp.path().join("外部 入口").join("scripts").join("launch.ps1");
        fs::create_dir_all(script.parent().unwrap()).unwrap();
        fs::write(
            &script,
            b"param([string]$Id, [string]$Action)\r\nWrite-Output ($Id + '/' + $Action)\r\n",
        )
        .unwrap();
        let path = script.to_str().unwrap();
        assert!(valid_id("officecli", path));
        assert_eq!(
            run("officecli", path, "open", true).unwrap().trim(),
            "officecli/open"
        );
    }
}
