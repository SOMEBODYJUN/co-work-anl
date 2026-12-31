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
    # The plugin name and upstream URL alone do not establish ownership.
    # Enumerate one directory at a time, rejecting junctions before descent.
    function Get-DockFiles([string]$Root) {
        $pending = New-Object 'System.Collections.Generic.Stack[string]'
        $pending.Push($Root)
        while ($pending.Count) {
            $nextFolder = $pending.Pop()
            foreach ($item in Get-ChildItem -LiteralPath $nextFolder -Force) {
                if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                    throw "保留含链接的 Skill Dock 目录，请核对 $($item.FullName)"
                }
                $name = $item.FullName.Substring($Root.Length + 1)
                if ($item.PSIsContainer) {
                    $pending.Push($item.FullName)
                    "dir $name"
                } elseif ($name -ne $marker) {
                    $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash
                    "$hash $name"
                }
            }
        }
    }
    $target = [IO.Path]::GetFullPath($target)
    $stage = [IO.Path]::GetFullPath($stage)
    $existing = Test-Path -LiteralPath $target
    if ($existing) {
        $receipt = Join-Path $target $marker
        if (((Get-Item -LiteralPath $target -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) -or ![IO.File]::Exists($receipt)) {
            throw "未接管现有 Skill Dock，请核对 $target 的插件来源和个人文件。"
        }
        $actual = @(Get-DockFiles $target | Sort-Object)
        $old = [IO.File]::ReadAllText((Join-Path $target 'plugin.json')) | ConvertFrom-Json
        if ($old.name -ne 'skill-dock' -or $old.repository -ne $source) { throw "保留本机插件，请核对 $target" }
        $previous = [IO.File]::ReadAllText($receipt) | ConvertFrom-Json
        if (!$previous.files -or ($previous.files -join "`n") -cne ($actual -join "`n")) {
            throw "保留本机新增或修改的 Skill Dock 文件，请核对 $target 后再装配。"
        }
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
        $files = @(Get-DockFiles $stage | Sort-Object)
        $stamp = [ordered]@{ archive = (Get-FileHash -LiteralPath $Archive -Algorithm SHA256).Hash; node = $Node; version = $version; files = $files }
        [IO.File]::WriteAllText((Join-Path $stage $marker), ($stamp | ConvertTo-Json), $utf8)
        if ($existing) {
            if ($previous.archive -eq $stamp.archive -and ($actual -join "`n") -ceq ($files -join "`n")) {
                return $target
            }
            [IO.Directory]::Move($target, $backup)
        }
        try {
            if ($existing -and (@(Get-DockFiles $backup | Sort-Object) -join "`n") -cne ($actual -join "`n")) {
                throw "插件在装配期间发生变化，已保留原目录。"
            }
            [IO.Directory]::Move($stage, $target)
        }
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
