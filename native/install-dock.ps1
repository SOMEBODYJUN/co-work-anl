# Dot-source from the verified installer. No global MCP or hook files are rewritten.
function Install-SkillDock {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory=$true)][string]$Archive,
        [Parameter(Mandatory=$true)][string]$Node,
        [string]$ConfigRoot = (Join-Path $env:USERPROFILE '.gemini/config')
    )
    $ErrorActionPreference = 'Stop'
    foreach ($file in @($Archive, $Node)) {
        if (![IO.Path]::IsPathRooted($file) -or ![IO.File]::Exists($file)) { throw "未找到所需文件 $file" }
    }
    $Node = [IO.Path]::GetFullPath($Node)
    if ([IO.Path]::GetFileName($Node) -ne 'node.exe' -or $Node -match '[%!"&|<>^\r\n]' -or $Node.StartsWith('\\')) {
        throw '请使用本机 Node 安装目录，不支持含命令解释符的路径。'
    }
    $version = & $Node -p "process.versions.node"
    if ($LASTEXITCODE -ne 0 -or [version]$version -lt [version]'22.12.0') { throw 'Skill Dock 需要 Node 22.12 或更新版本。' }
    $plugins = Join-Path $ConfigRoot 'plugins'
    [void][IO.Directory]::CreateDirectory($plugins)
    $target = Join-Path $plugins 'skill-dock'
    $nonce = [Guid]::NewGuid().ToString('N')
    $stage = Join-Path $ConfigRoot ('.skill-dock-stage-' + $nonce)
    $backup = Join-Path $ConfigRoot ('.skill-dock-backup-' + $nonce)
    $source = 'https://github.com/gjellerup1857/antigravity-skill-dock'
    $marker = '.workstation-install.json'
    $utf8 = New-Object System.Text.UTF8Encoding($false)
    $existing = Test-Path -LiteralPath $target
    if ($existing) {
        $old = Join-Path $target 'plugin.json'
        if (((Get-Item -LiteralPath $target -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -or ![IO.File]::Exists($old)) {
            throw "保留原有目录，请核对 $target"
        }
        $previous = [IO.File]::ReadAllText($old) | ConvertFrom-Json
        if ($previous.name -ne 'skill-dock' -or $previous.repository -ne $source) { throw "另一个插件占用了 $target，未修改。" }
    }
    try {
        [void][IO.Directory]::CreateDirectory($stage)
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        [IO.Compression.ZipFile]::ExtractToDirectory($Archive, $stage)
        foreach ($part in @('plugin.json','dist/server.mjs','dist/app.html','hooks.json','mcp_config.json','scripts/session-check.mjs','scripts/track-workspace.mjs','skills/skill-dock-assistant/SKILL.md','LICENSE','NOTICE.md','THIRD-PARTY-NOTICES.txt')) {
            if (![IO.File]::Exists((Join-Path $stage $part))) { throw "Skill Dock 包内容缺失 $part" }
        }
        $manifest = [IO.File]::ReadAllText((Join-Path $stage 'plugin.json')) | ConvertFrom-Json
        if ($manifest.name -ne 'skill-dock' -or $manifest.repository -ne $source) { throw '插件来源与锁定的上游不符。' }
        $serverFile = Join-Path $stage 'mcp_config.json'
        $servers = [IO.File]::ReadAllText($serverFile) | ConvertFrom-Json
        $servers.mcpServers.dock.command = $Node
        [IO.File]::WriteAllText($serverFile, ($servers | ConvertTo-Json -Depth 15), $utf8)
        $hooksFile = Join-Path $stage 'hooks.json'
        $hooks = [IO.File]::ReadAllText($hooksFile) | ConvertFrom-Json
        $hook = $hooks.'skill-dock-sync-reminder'
        $hook.SessionStart[0].command = '"' + $Node + '" ./scripts/session-check.mjs'
        $hook.PreInvocation[0].command = '"' + $Node + '" ./scripts/track-workspace.mjs'
        [IO.File]::WriteAllText($hooksFile, ($hooks | ConvertTo-Json -Depth 15), $utf8)
        $stamp = [ordered]@{ archive = (Get-FileHash -LiteralPath $Archive -Algorithm SHA256).Hash; node = $Node; version = $version }
        [IO.File]::WriteAllText((Join-Path $stage $marker), ($stamp | ConvertTo-Json), $utf8)
        if ($existing) {
            $same = $true
            foreach ($file in (Get-ChildItem -LiteralPath $stage -File -Recurse -Force)) {
                $prior = Join-Path $target $file.FullName.Substring($stage.Length + 1)
                if (![IO.File]::Exists($prior) -or (Get-FileHash -LiteralPath $prior).Hash -ne (Get-FileHash -LiteralPath $file.FullName).Hash) {
                    $same = $false
                    break
                }
            }
            if ($same) { return $target }
            [IO.Directory]::Move($target, $backup)
        }
        try { [IO.Directory]::Move($stage, $target) }
        catch {
            if ($existing -and ![IO.Directory]::Exists($target)) { [IO.Directory]::Move($backup, $target) }
            throw
        }
        # Runtime libraries live in ~/.skill-dock, outside this managed plugin.
        # The temporary rollback directory is discarded after the replacement succeeds.
        if ($existing) { [IO.Directory]::Delete($backup, $true) }
        return $target
    }
    finally {
        if ([IO.Directory]::Exists($stage)) { [IO.Directory]::Delete($stage, $true) }
    }
}
