"""Collect source-level update-channel observations without starting Cage."""
import argparse
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys


REPO = Path(__file__).resolve().parents[5]
ROOT = "super-cage/"


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=REPO, env=dict(os.environ, GIT_NO_LAZY_FETCH="1"),
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout


def source(commit, path):
    return git("show", f"{commit}:{path}")


def capture(pattern, text):
    match = re.search(pattern, text)
    return match[1] if match else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="Locally available source commit")
    args = parser.parse_args()
    commit = git("rev-parse", "--verify", "--end-of-options", f"{args.ref}^{{commit}}").strip()
    version = source(commit, ROOT + "VERSION").strip()
    workflow = source(commit, ".github/workflows/codex-sandbox-windows.yml")
    build = source(commit, ROOT + "scripts/build-windows.ps1")
    backend = source(commit, ROOT + "desktop/windows/Backend.cs")
    native = source(commit, ROOT + "desktop/windows/AppUpdater.cs")
    panel = source(commit, ROOT + "ui/src/about-settings.jsx")
    routing = source(commit, ROOT + "internal/workbench/server.go")
    handler = source(commit, ROOT + "internal/workbench/about.go")
    about = source(commit, ROOT + "internal/appupdate/about.go")
    update = source(commit, ROOT + "internal/appupdate/update.go")
    catalog = source(commit, ROOT + "internal/appupdate/catalog/catalog.go")
    readme = source(commit, ROOT + "packaging/windows/README.txt")

    # Treat unrecognized call chains as missing observations. A source edit alone
    # cannot make this probe claim that the corresponding product behavior passed.
    native_repo = capture(
        r'ReleasesPage\s*=>\s*Backend\.CodexSandboxPreview\s*\?\s*"https://github\.com/([^/]+/[^/]+)/actions/',
        native,
    )
    preview_marker = (
        "CAGE_CODEX_SANDBOX_PREVIEW: '1'" in workflow
        and "CAGE_CODEX_SANDBOX_PREVIEW -eq '1'" in build
        and "WriteAllText((Join-Path $resources 'codex-sandbox-preview')" in build
        and 'File.Exists(Path.Combine(AppContext.BaseDirectory, "resources", "codex-sandbox-preview"))' in backend
    )
    manual = re.search(
        r'if \(Backend\.CodexSandboxPreview\)\s*\{\s*if [^\n]*\n\s*Change\("manual"[^\n]*\n\s*return new\(state\);',
        native,
    ) is not None
    about_routes = (
        'api("/client/about", {},' in panel
        and 'HandleFunc("POST /api/client/about", s.appAbout)' in routing
        and "appupdate.CheckAbout(r.Context(), path)" in handler
        and 'const repositoryAPI = "https://api.github.com/repos/" + repository' in about
        and 'repositoryAPI+"/commits/main"' in about
        and "metadata(ctx, client, releasesURL, &releases)" in about
        and "const repository = catalog.Repository" in update
        and "const releasesURL = catalog.ReleasesURL" in update
        and 'const ReleasesURL = "https://api.github.com/repos/" + Repository + "/releases?per_page=100"' in catalog
    )
    about_repo = capture(r'(?:const|var) Repository = "([^"]+)"', catalog) if about_routes else None
    preview_update_repo = capture(r"\$updateRepository = '([^']+)'", build)
    if "if ($env:CAGE_CODEX_SANDBOX_PREVIEW -eq '1') { $updateRepository = 'SOMEBODYJUN/co-work-anl' }" in build:
        preview_update_repo = "SOMEBODYJUN/co-work-anl"
    preview_readme_rewrite = "Replace('github.com/sweetcornna/Super-Cage', 'github.com/SOMEBODYJUN/co-work-anl')" in build
    preview_distribution = bool(preview_marker and preview_update_repo and preview_readme_rewrite)
    if preview_distribution:
        # The preview build injects the same repository into cage.exe and
        # rewrites the installed README. Source files keep the stable defaults
        # for regular releases.
        about_repo = preview_update_repo
    readme_bundled = "Copy-Item -LiteralPath 'packaging/windows/README.txt'" in build
    readme_repos = sorted(set(re.findall(r'https://github\.com/([^/\s]+/[^/\s]+)', readme)))
    readme_repos = readme_repos if readme_bundled else []
    if preview_distribution:
        readme_repos = [preview_update_repo]
    source_trace_complete = preview_marker and manual and native_repo and about_repo and readme_repos
    mismatched = native_repo != about_repo or any(repo != native_repo for repo in readme_repos)
    source_status = "FAIL" if source_trace_complete and mismatched else "UNVERIFIED"

    expected_name = f"Codex-Cage-{version}-windows-amd64-setup-unsigned.exe"
    artifact_root = REPO / ROOT / "_output/release-windows"
    artifact_files = (expected_name, "SHA256SUMS", "windows-desktop-build-metadata.json")
    files_present = [name for name in artifact_files if (artifact_root / name).is_file()]
    target_os = platform.system()
    target_ready = target_os == "Windows" and len(files_present) == len(artifact_files)
    platform_tools = {
        name: shutil.which(name) is not None
        for name in ("pwsh", "dotnet", "qemu-system-x86_64", "adb")
    }
    commit_message = git("show", "-s", "--format=%B", commit)
    skip_marker = (
        "[skip windows]" in commit_message
        and "!contains(github.event.head_commit.message, '[skip windows]')" in workflow
    )
    observations = [
        {
            "id": "L-02-source",
            "status": source_status,
            "expected": "Both Windows preview update entries and shipped instructions use the preview distribution.",
            "observed": {
                "commit": commit,
                "version": version,
                "native_preview_repository": native_repo,
                "native_preview_manual": manual,
                "preview_marker_chain": preview_marker,
                "workbench_metadata_repository": about_repo,
                "bundled_readme_repositories": readme_repos,
                "preview_distribution_override": preview_distribution,
            },
        },
        {
            "id": "L-02-target",
            "status": "UNVERIFIED" if target_ready else "BLOCKED",
            "expected": "Install the exact build on Windows x64, inspect both update entries and the installed README.",
            "observed": {
                "commit": commit,
                "host": target_os,
                "arch": platform.machine(),
                "tools_on_path": platform_tools,
                "expected_installer": expected_name,
                "local_artifact_files": files_present,
                "windows_package_condition_excludes_commit": skip_marker,
            },
        },
    ]
    print(json.dumps(observations, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        print(f"Platform probe requires a local Git commit with all source files ({error.returncode}).", file=sys.stderr)
        sys.exit(2)
