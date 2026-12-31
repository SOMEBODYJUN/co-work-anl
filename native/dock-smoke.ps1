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
foreach ($event in @('SessionStart','PreInvocation')) {
    $command = $hooks.'skill-dock-sync-reminder'.$event[0].command
    $start = New-Object Diagnostics.ProcessStartInfo
    $start.FileName = Join-Path $env:SystemRoot 'System32/cmd.exe'
    $start.Arguments = '/d /s /c "' + $command + '"'
    $start.WorkingDirectory = $plugin
    $start.UseShellExecute = $false
    $start.RedirectStandardInput = $true
    $start.RedirectStandardOutput = $true
    $proc = [Diagnostics.Process]::Start($start)
    $payload = @{workspacePaths=@($dir)} | ConvertTo-Json -Compress
    $bytes = [Text.Encoding]::UTF8.GetBytes($payload)
    $proc.StandardInput.BaseStream.Write($bytes,0,$bytes.Length)
    $proc.StandardInput.Close()
    if (!$proc.WaitForExit(10000)) { $proc.Kill(); throw "Timeout $event" }
    $result = $proc.StandardOutput.ReadToEnd().Trim()
    $scriptState = [IO.File]::ReadAllText((Join-Path $env:PLUGIN_DATA 'active-workspace.json')) | ConvertFrom-Json
    if ($proc.ExitCode -ne 0 -or $scriptState.workspace -ne $dir -or $scriptState.hookEvent -ne $event -or $result -ne '{}') { throw "Hook failed $event" }
    Write-Host "Verified $event"
}
& $node --check (Join-Path $plugin 'dist/server.mjs')
if ($LASTEXITCODE -ne 0) { throw 'Server syntax error' }
