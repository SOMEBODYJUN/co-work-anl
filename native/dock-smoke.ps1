# Run in an isolated Windows PowerShell 5.1 runner with Node 24.
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') { throw 'Hosted CI only' }
Set-Location $PSScriptRoot
. ./install-dock.ps1
$dir = Join-Path $env:RUNNER_TEMP '独立 Dock 测试'
$cfg = Join-Path $dir '配置'
$nodeDir = Join-Path $dir 'Node 运行时'
$node = Join-Path $nodeDir 'node.exe'
[void][IO.Directory]::CreateDirectory($nodeDir)
[void][IO.Directory]::CreateDirectory($cfg)
Copy-Item -LiteralPath (Get-Command node.exe).Source -Destination $node
$zip = (Get-Item -Path 'out/Skill-Dock-*.zip').FullName
$other = Join-Path $cfg 'mcp_config.json'
[IO.File]::WriteAllText($other, '{"mcpServers":{"retained":{"command":"example"}}}')
$before = (Get-FileHash -LiteralPath $other).Hash
$plugin = Install-SkillDock -Archive $zip -Node $node -ConfigRoot $cfg
$again = Install-SkillDock -Archive $zip -Node $node -ConfigRoot $cfg
if ($plugin -ne $again -or (Get-FileHash -LiteralPath $other).Hash -ne $before) { throw 'Configuration changed' }
if (@(Get-ChildItem -Force -LiteralPath $cfg -Filter '.skill-dock-backup-*').Count) { throw 'Identical install created a backup' }
$servers = [IO.File]::ReadAllText((Join-Path $plugin 'mcp_config.json')) | ConvertFrom-Json
if ($servers.mcpServers.dock.command -ne $node) { throw 'Wrong executable' }
$hooks = [IO.File]::ReadAllText((Join-Path $plugin 'hooks.json')) | ConvertFrom-Json
$env:PLUGIN_DATA = Join-Path $dir '插件数据'
$env:PLUGIN_ROOT = $plugin
[void][IO.Directory]::CreateDirectory($env:PLUGIN_DATA)
& $node ./windows-hooks.cjs
if ($LASTEXITCODE -ne 0) { throw 'Native command hook failed' }
& $node --check (Join-Path $plugin 'dist/server.mjs')
if ($LASTEXITCODE -ne 0) { throw 'Server syntax error' }
# The installer must not replace a directory with private files or local changes.
function Assert-DockPreserved([string]$File) {
    $beforeChange = (Get-FileHash -LiteralPath $File).Hash
    $refused = $false
    try { [void](Install-SkillDock -Archive $zip -Node $node -ConfigRoot $cfg) }
    catch { $refused = $_.Exception.Message -match '保留本机|未接管' }
    if (!$refused -or $beforeChange -ne (Get-FileHash -LiteralPath $File).Hash) {
        throw 'Local plugin edits were not protected'
    }
}
$private = Join-Path $plugin 'skills/本机资料.txt'
[IO.File]::WriteAllText($private, 'test note')
Assert-DockPreserved $private
[IO.File]::Delete($private)
$changed = Join-Path $plugin 'mcp_config.json'
[IO.File]::WriteAllText($changed,'{"private_setting":true}')
Assert-DockPreserved $changed
[IO.File]::Delete((Join-Path $plugin '.workstation-install.json'))
Assert-DockPreserved $changed
Write-Host 'Verified added files, local modifications and unmanaged plugin preservation'
