# Personal Proxy v3.3: Windows host assembly from verified, complete release files.
[CmdletBinding()]
param(
    [string]$InstallRoot = 'D:\AIOS\PersonalProxy',
    [string]$PayloadDir = 'D:\AIOS\packages',
    [string]$PackagesDir = 'D:\Tools\packages',
    [string]$SkillsRoot = 'D:\AIOS\Skills',
    [string]$PersonalRoot = 'D:\Personal',
    [string]$ConfigRoot = (Join-Path $env:USERPROFILE '.gemini\config'),
    [ValidateSet('System','Direct')][string]$NetworkRoute = 'System',
    [switch]$Offline,
    [switch]$SkipOfficial,
    [ValidatePattern('^[a-zA-Z0-9_.-]+$')][string]$Distro = 'Ubuntu-24.04',
    [switch]$PrepareColab
)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object Text.UTF8Encoding($false)
[Console]::OutputEncoding = $utf8
$OutputEncoding = $utf8
if ($env:OS -ne 'Windows_NT' -or -not [Environment]::Is64BitProcess -or $env:PROCESSOR_ARCHITECTURE -ne 'AMD64') {
    throw '请从 Windows x64 宿主 PowerShell 运行，不能在豆包隔离沙箱或 WSL 中安装。'
}
$nativeShell = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
if ((Get-Process -Id $PID).Path -ne $nativeShell) {
    throw "请用宿主程序运行本入口：$nativeShell -NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
}
$stateDir = Join-Path $env:LOCALAPPDATA 'PersonalProxy'
[void][IO.Directory]::CreateDirectory($stateDir)
$record = Join-Path $stateDir 'install.json'
$inventoryFile = Join-Path $stateDir 'launch.json'
$previous = $null
if ([IO.File]::Exists($record)) {
    $previous = [IO.File]::ReadAllText($record) | ConvertFrom-Json
    if ($previous.schema -ne 1 -or -not $previous.paths.Root) { throw "请先核对并保留非本版装配状态 $record" }
    if ($previous.paths.Root -eq $PSScriptRoot) {
        $keys = @{ InstallRoot='Root'; PayloadDir='Payloads'; PackagesDir='Packages'; SkillsRoot='Skills'
            PersonalRoot='Personal'; ConfigRoot='Config'; Distro='Distro' }
        foreach ($key in $keys.Keys) {
            $property = $keys[$key]
            if (-not $PSBoundParameters.ContainsKey($key)) { Set-Variable $key $previous.paths.$property }
        }
    }
}
foreach ($key in @('InstallRoot','PayloadDir','PackagesDir','SkillsRoot','PersonalRoot','ConfigRoot')) {
    $value = Get-Variable -Name $key -ValueOnly
    if ($value -notmatch '^[A-Za-z]:[\\/]' -or $value -match '[\r\n"]') { throw '装配目录必须是本机绝对路径。' }
    $value = [IO.Path]::GetFullPath($value).TrimEnd('\')
    if ($value.Length -lt 4 -or $value -match '^D:\\K70 PRO(\\|$)') { throw "请保留此目录并选择其他装配位置 $value" }
    Set-Variable -Name $key -Value $value
}
$PayloadDir = (Resolve-Path -LiteralPath $PayloadDir).ProviderPath
# The outer entry verifies the whole archive. Recheck the bootstrap's
# dependencies as well, including when resuming from the installed copy.
$indexPath = Join-Path $PSScriptRoot 'delivery\core-files.json'
$index = [IO.File]::ReadAllText($indexPath) | ConvertFrom-Json
foreach ($required in @('bootstrap_local.ps1','scripts/lib/native.ps1','scripts/lib/runtime.ps1',
                        'scripts/deploy.py','scripts/professional.py','delivery/native-packages.json')) {
    $entry = Join-Path $PSScriptRoot $required
    if ($index.schema -ne 1 -or -not $index.files.$required -or
        (Get-FileHash -LiteralPath $entry -Algorithm SHA256).Hash -ne $index.files.$required) {
        throw "装配文件不完整。请从同一版 Start 包恢复 $required"
    }
}
. (Join-Path $PSScriptRoot 'scripts\lib\native.ps1')
. (Join-Path $PSScriptRoot 'scripts\lib\runtime.ps1')
$report = New-Object Collections.Generic.List[object]
$inventory = @{}
$paths = [ordered]@{ Root=$InstallRoot; Payloads=$PayloadDir; Packages=$PackagesDir; Skills=$SkillsRoot
    Personal=$PersonalRoot; Config=$ConfigRoot; Shell=$nativeShell; Distro=$Distro }
$life = Join-Path $PersonalRoot 'Life'
$projects = Join-Path $PersonalRoot 'Projects\Art'
$launcher = Join-Path $InstallRoot 'scripts\launch.ps1'
$deploy = Join-Path $InstallRoot 'scripts\deploy.py'
$menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Personal Proxy'
$paths.StartMenu = $menu

function Add-Result([string]$Name, [string]$Status, [string]$Detail) {
    $report.Add([pscustomobject]@{ Name=$Name; Status=$Status; Detail=$Detail })
}
function Step([string]$Name, [scriptblock]$Operation, [string]$Detail='', [string]$Status='READY') {
    Write-Host "`n正在装配：$Name"
    try {
        & $Operation
        Add-Result $Name $Status $Detail
    } catch {
        $message = $_.Exception.Message
        Add-Result $Name 'FAILED' $message
        Write-Warning "$($Name)：$message"
    }
}
function Save-Assembly([string]$Phase) {
    $state = [ordered]@{ schema=1; phase=$Phase; checked=[DateTimeOffset]::Now.ToString('o')
        paths=$paths; steps=$report.ToArray() }
    Write-LocalJson $record $state
    Write-LocalJson $inventoryFile $inventory
}
function Run-Python([string[]]$Arguments) {
    & $paths.Python -I -B -X utf8 @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$([IO.Path]::GetFileName($Arguments[0])) $($Arguments[1]) 未完成（退出码 $LASTEXITCODE）。按上方提示修复后重跑装配。" }
}
function Register-Station([string]$Id, [string]$Version) {
    $inventory[$Id] = @{ path=$launcher; version=$Version }
}
function Assert-Asset($Asset) {
    $name = if ($Asset.file) { $Asset.file } else { $Asset.filename }
    if (-not $name -or $name -ne [IO.Path]::GetFileName($name)) { throw '发行清单缺少有效文件名。' }
    $file = Join-Path $PayloadDir $name
    if (-not (Test-NativeFile $file $Asset.bytes $Asset.sha256)) { throw "从发行套件恢复缺失或校验失败的文件 $file" }
    return $file
}
function Get-AppVersion([string]$File, [string]$Fallback) {
    $version = [Diagnostics.FileVersionInfo]::GetVersionInfo($File).ProductVersion
    if ($version) { return $version }
    return $Fallback
}
function Set-MenuLink([string]$Title, [string]$Target, [string]$Parameters='', [string]$Icon='') {
    $file = Join-Path $menu "$Title.lnk"
    $marked = 'Personal Proxy v3.3 | ' + $Title
    $link = $wsh.CreateShortcut($file)
    if ([IO.File]::Exists($file) -and $link.Description -ne $marked) {
        throw "保留同名个人快捷方式 $file"
    }
    if (-not [IO.File]::Exists($Target) -and -not [IO.Directory]::Exists($Target)) { throw "快捷方式目标不存在 $Target" }
    $link.TargetPath = $Target
    $link.Arguments = $Parameters
    $link.WorkingDirectory = Split-Path -Parent $Target
    $link.Description = $marked
    if ($Icon) { $link.IconLocation = "$Icon,0" }
    $link.Save()
}
function Install-Menu {
    [void][IO.Directory]::CreateDirectory($menu)
    $wsh = New-Object -ComObject WScript.Shell
    $issues = New-Object Collections.Generic.List[string]
    $links = [ordered]@{
        harnesskit='HarnessKit 个人工作站'; gopeed='Gopeed 下载'; localsend='LocalSend 文件传输'
        syncclipboard='SyncClipboard 剪贴板'; everything='Everything 文件搜索'; obsidian='Obsidian 笔记'
        hermes='Hermes 日常助手'; bookkeeping='Bookkeeping 账本'; monica='Monica 个人档案'
        trendradar='TrendRadar 今日阅读'; ocr='Texo 公式识别'; pygwalker='PyGWalker 数据探索'
        art='Shotcut 影视剪辑'; pdf4qt='PDF4QT 编辑器'; flow='Google Flow 创作'
        notebook='Colab 在线笔记本'; notebooklm='NotebookLM 阅读'; handbook='中文使用手册'
    }
    foreach ($id in $links.Keys) {
        try {
            $title = $links[$id]
            $entry = $inventory[$id]
            if ($id -eq 'handbook') {
                $manual = Join-Path $InstallRoot 'docs\handbook\index.html'
                if (-not [IO.File]::Exists($manual)) { $manual = Split-Path $manual }
                Set-MenuLink $title $manual
            } elseif ($id -eq 'harnesskit' -and $paths.HarnessKit) {
                Set-MenuLink $title $paths.HarnessKit
            } elseif ($id -eq 'hermes' -and $entry) {
                Set-MenuLink $title (Join-Path $env:SystemRoot 'explorer.exe') (ConvertTo-NativeArgument $entry.path)
            } elseif ($entry -and $entry.path -ne $launcher) {
                Set-MenuLink $title $entry.path
            } elseif ($entry -or $id -in @('flow','notebook','notebooklm')) {
                $cmd = '-NoProfile -ExecutionPolicy Bypass -File ' + (ConvertTo-NativeArgument $launcher) + " -Id $id -Action open"
                $icon = if ($id -eq 'pdf4qt') { Join-Path $PackagesDir 'learning-33\pdf4qt\Pdf4QtEditor.exe' }
                    elseif ($id -eq 'art') { $paths.Shotcut } else { $paths.HarnessKit }
                Set-MenuLink $title $nativeShell $cmd $icon
            } else {
                $file = Join-Path $menu "$title.lnk"
                if ([IO.File]::Exists($file) -and $wsh.CreateShortcut($file).Description -eq "Personal Proxy v3.3 | $title") {
                    [IO.File]::Delete($file)
                }
            }
        } catch { $issues.Add($_.Exception.Message) }
    }
    if ($issues.Count) { throw ($issues -join ' / ') }
}

$before = Get-LaunchEnvironment
$lock = [IO.File]::Open((Join-Path $stateDir 'assembly.lock'),'OpenOrCreate','ReadWrite','None')
try {
    $env:NODE_OPTIONS = $null
    $env:NODE_PATH = $null
    $env:PYTHONUTF8 = '1'
    $base = Install-NativePackages -PayloadDir $PayloadDir -PackagesDir $PackagesDir -Ids @('python') -Offline
    $paths.Python = $base.python
    Run-Python @((Join-Path $PSScriptRoot 'scripts\deploy.py'),'core','--source',$PSScriptRoot,'--target',$InstallRoot)
    . (Join-Path $InstallRoot 'scripts\lib\native.ps1')
    . (Join-Path $InstallRoot 'scripts\lib\runtime.ps1')
    Add-Result 'Windows x64 / Python 3.12' 'READY' $paths.Python
    foreach ($runtime in @('node','uv')) {
        Step $runtime {
            $installed = Install-NativePackages -PayloadDir $PayloadDir -PackagesDir $PackagesDir -Ids @($runtime) -Offline
            if ($runtime -eq 'node') { $paths.Node = $installed.node } else { $paths.Uv = $installed.uv }
        }
    }
    $data = [IO.File]::ReadAllText((Join-Path $InstallRoot 'delivery\stations.json')) | ConvertFrom-Json
    $apps = ([IO.File]::ReadAllText((Join-Path $InstallRoot 'delivery\native-ui.json')) | ConvertFrom-Json).files
    $learning = ([IO.File]::ReadAllText((Join-Path $InstallRoot 'delivery\learning.json')) | ConvertFrom-Json).files
    $art = ([IO.File]::ReadAllText((Join-Path $InstallRoot 'delivery\art.json')) | ConvertFrom-Json).files
    $studyArgs = @((Join-Path $InstallRoot 'stations\learning\entry.py'), '--home', (Join-Path $PersonalRoot 'Study'),
        '--packages', $PackagesDir, '--assets', $PayloadDir, '--config-root', $ConfigRoot, '--distro', $Distro)
    if ($paths.Node) { $studyArgs += @('--node',$paths.Node) }
    $lifeArgs = @('--life', $life, '--packages', $PackagesDir, '--payloads', $PayloadDir)
    $station = Join-Path $InstallRoot 'stations\monica\station.py'
    $bookArgs = @($deploy, 'bookkeeping') + $lifeArgs
    foreach ($name in @('gopeed','localsend','syncclipboard','everything','es','ripgrep','rclone')) {
        Step $name {
            $installed = Install-NativePackages -PayloadDir $PayloadDir -PackagesDir $PackagesDir -Ids @($name) -Offline
            $file = $installed[$name]
            $inventory[$name] = @{ path=$file; version=(Get-AppVersion $file (Get-NativePackage $name).version) }
        }
    }
    Step 'HarnessKit' {
        . (Join-Path $InstallRoot 'native\install-webview.ps1')
        $paths.WebView2 = Install-WorkstationWebView -PayloadDir $PayloadDir
        $exe = Run-Python @($deploy,'desktop','--source',$InstallRoot,'--payloads',$PayloadDir,'--packages',$PackagesDir)
        if (-not [IO.File]::Exists($exe)) { throw 'HarnessKit 发行包内缺少原生程序。' }
        $paths.HarnessKit = $exe
    }
    Step 'Skill Dock' {
        . (Join-Path $InstallRoot 'native\install-dock.ps1')
        $zip = Assert-Asset ($apps | Where-Object { $_.id -eq 'skill-dock' })
        $paths.SkillDock = Install-SkillDock -Archive $zip -Node $paths.Node -ConfigRoot $ConfigRoot
    } '已配置原生插件、MCP 和钩子。重启 Antigravity 后核对加载。'
    Step '专业方法' {
        $methods = [IO.File]::ReadAllText((Join-Path $InstallRoot 'delivery\professional.json')) | ConvertFrom-Json
        [void](Assert-Asset $methods)
        Run-Python @((Join-Path $InstallRoot 'scripts\professional.py'),'install','--skills-root',$SkillsRoot,
            '--payloads',$PayloadDir,'--config-root',$ConfigRoot)
        $paths.SkillsCli = Join-Path $SkillsRoot 'runtime\node_modules\skills\bin\cli.mjs'
    } '已登记 Antigravity 原生发现。由本人会话核对 /skills。'
    Step 'Bookkeeping' {
        Run-Python (@($station,'bookkeeping','prepare') + $lifeArgs)
        Run-Python $bookArgs
        Register-Station 'bookkeeping' ($data.files | Where-Object { $_.id -eq 'bookkeeping' }).version
    }
    if ($inventory.bookkeeping) {
        Step 'Antigravity · Bookkeeping' {
            Run-Python @((Join-Path $InstallRoot 'scripts\professional.py'),'link','--skills-root',$SkillsRoot,
                '--config-root',$ConfigRoot,'--path',(Join-Path $PackagesDir 'Bookkeeping'))
        }
    }
    Step 'TrendRadar / 阅读提取' {
        Run-Python (@($station,'trendradar','prepare') + $lifeArgs)
        $paths.TrendRadar = Join-Path $PackagesDir 'TrendRadar'
    } '已配置编辑器与文章提取工具。采集还需要 Docker 和镜像。'
    foreach ($group in @('monica','trendradar')) {
        Step "$group · 镜像" {
            $ids = if ($group -eq 'monica') { @('monica','mariadb') } else { @('rsshub','trendradar-mcp') }
            foreach ($id in $ids) { [void](Assert-Asset ($data.images | Where-Object { $_.id -eq $id })) }
            $paths[$group + 'Images'] = $true
        } '已核对两件 Linux amd64 离线镜像。首次打开时导入。' 'VERIFIED'
    }
    Step '学习与文档' {
        Run-Python ($studyArgs + @('--no-obsidian','install'))
        foreach ($pair in @('officecli','pandoc','pdf4qt','ocr','data')) {
            $id = if ($pair -eq 'data') { 'pygwalker' } else { $pair }
            $item = $learning | Where-Object { $_.id -eq $pair }
            $version = [string]$item.version
            if ($version.Length -ge 40) { $version = $version.Substring(0,8) }
            Register-Station $id $version
        }
    } '已装配 Texo、PyGWalker、OfficeCLI、PDF4QT、Pandoc 和绘图方法。'
    if ($inventory.officecli) {
        $paths.OfficeCli = Join-Path $PackagesDir 'learning-33\officecli\officecli.exe'
        Step 'OfficeCLI 路径' { Run-Python @($deploy,'office-rule','--packages',$PackagesDir,'--config-root',$ConfigRoot) }
    }
    Step 'Qlib 离线依赖' {
        [void](Assert-Asset ($learning | Where-Object { $_.id -eq 'qlib' }))
    } '首次运行 pp.cmd -Id qlib 时建立独立环境。' 'VERIFIED'
    Step 'Colab CLI 离线依赖' {
        $item = $learning | Where-Object { $_.id -eq 'colab' }
        [void](Assert-Asset $item)
        $paths.ColabVersion = $item.version
    } '在现有 WSL Ubuntu 24.04 内按需装配。网页可直接访问。' 'VERIFIED'
    if ($PrepareColab -or ($previous.paths.ColabReady -and $previous.paths.Distro -eq $Distro)) {
        Step 'Colab CLI / WSL' {
            $help = Run-Python ($studyArgs + @('colab','--help'))
            if (-not ($help -match 'colab')) { throw '未获得原生 Colab CLI 帮助。' }
            $paths.ColabReady = $true
            Register-Station 'colab' $paths.ColabVersion
        }
    }
    Step 'Shotcut' {
        Run-Python @((Join-Path $InstallRoot 'stations\art\art.py'),'install','--assets',$PayloadDir,
            '--packages',$PackagesDir,'--projects',$projects)
        $version = ($art | Where-Object { $_.id -eq 'shotcut' }).version
        $paths.Shotcut = Join-Path $PackagesDir "Art\Shotcut-$version\shotcut.exe"
        Register-Station 'art' $version
    }
    Step 'Drive 交接' {
        & (Join-Path $InstallRoot 'stations\cloud\schedule.ps1') -Action Setup -Python $paths.Python `
            -Rclone $inventory.rclone.path -Exchange (Join-Path $PersonalRoot 'Inbox\CloudExchange')
    } '本机配置已核对。首次需本人选择 OAuth 客户端并授权。'
    Save-Assembly 'bundled'
    # Publish working local applications before the multi-GB publisher steps.
    try { Install-Menu } catch { Write-Warning $_.Exception.Message }
    # A slow publisher download cannot prevent local tools being used.
    Step 'Obsidian' {
        $params = @($deploy, 'obsidian', '--payloads', $PayloadDir)
        if ($SkipOfficial) { $params += '--existing' }
        if ($Offline) { $params += '--offline' }
        $exe = Run-Python $params
        if ($exe) { $inventory.obsidian = @{path=$exe; version=(Get-AppVersion $exe '已安装')} }
        elseif ($SkipOfficial) { Add-Result 'Obsidian 官方安装' 'SKIPPED' '未发现现有安装，去掉 -SkipOfficial 可继续。' }
    } '优先使用已有应用，原有 Vault 未打开或迁移。' $(if ($SkipOfficial) { 'CHECKED' } else { 'READY' })
    foreach ($name in @('docker','hermes')) {
        Step $name {
            if ($SkipOfficial) {
                $current = Resolve-NativePackage -Id $name -PackagesDir $PackagesDir
                if (-not $current) {
                    Add-Result "$name 官方安装" 'SKIPPED' '没有现有应用。去掉 -SkipOfficial 可接续官方安装。'
                    return
                }
                $installed = @{}
                $installed[$name] = $current
            } else {
                $installed = Install-NativePackages -PayloadDir $PayloadDir -PackagesDir $PackagesDir -Ids @($name) `
                    -NetworkRoute $NetworkRoute -Offline:$Offline
            }
            if ($name -eq 'docker') {
                $desktop = $installed.docker
                $cli = Join-Path (Split-Path $desktop) 'resources\bin\docker.exe'
                if (-not [IO.File]::Exists($cli)) { throw "缺少 Docker 原版命令 $cli" }
                & $cli compose version
                if ($LASTEXITCODE) { throw '请核查 Docker Desktop 自带 Compose v2。' }
                $paths.DockerDesktop = $desktop
                $paths.DockerCli = $cli
            } else {
                $inventory.hermes = @{ path=$installed.hermes; version=(Get-NativePackage hermes).version }
                $paths.HermesCli = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps\hermes.exe'
            }
        } '首次启动的本人授权与实际会话另行确认。' $(if ($SkipOfficial) { 'CHECKED' } else { 'READY' })
        if ($name -eq 'docker') {
            if ($paths.DockerCli -and $paths.monicaImages) {
                Step 'Monica' {
                    Run-Python (@($station,'monica','prepare') + $lifeArgs)
                    $tag = ($data.images | Where-Object { $_.id -eq 'monica' }).tag
                    Register-Station 'monica' $tag.Split(':')[-1]
                } '首次开站导入镜像并创建 Docker 数据卷，需本人处理 Desktop 条款。' 'ON_DEMAND'
            }
            if ($paths.DockerCli -and $paths.trendradarImages -and $paths.TrendRadar) {
                Register-Station 'trendradar' ($data.files | Where-Object { $_.id -eq 'trendradar' }).version
                $mcp = @($deploy,'mcp','--docker',$paths.DockerCli,'--docker-desktop',$paths.DockerDesktop) + $lifeArgs
                Step 'Antigravity · TrendRadar MCP' {
                    Run-Python ($mcp + @('--config-root',$ConfigRoot))
                } '已登记原生 stdio 服务。首次按需启用。'
            }
            Save-Assembly 'docker'
        }
    }
    if ($inventory.hermes) {
        if (-not [IO.File]::Exists($paths.HermesCli)) {
            Add-Result 'Hermes CLI' 'PENDING_DEVICE' '请打开 Hermes 完成初始化，启用官方 hermes.exe 应用执行别名，重跑装配。'
        } else {
            if ($inventory.bookkeeping) {
                Step 'Hermes · Bookkeeping' {
                    Run-Python ($bookArgs + @('--hermes-cli',$paths.HermesCli))
                } '已核对原生 skills.external_dirs。'
            }
            if ($inventory.trendradar) {
                Step 'Hermes · TrendRadar MCP' {
                    Run-Python ($mcp + @('--hermes-cli',$paths.HermesCli))
                } '已登记原生 stdio 服务。首次按需启用。'
            }
        }
    }
    Step '开始菜单' { Install-Menu } $menu
    $failed = @($report | Where-Object { $_.Status -in @('FAILED','PENDING_DEVICE') })
    $phase = if ($failed.Count) { 'partial' } else { 'complete' }
    Save-Assembly $phase
    $report | Format-Table Name,Status,Detail -Wrap -AutoSize
    Write-Host "本机状态 $record"
    if ($failed.Count) {
        Write-Warning '已保留独立完成的组件。按提示完成修复或本人初始化后，运行相同命令继续。'
        exit 2
    }
    exit 0
} finally {
    $lock.Dispose()
    Restore-LaunchEnvironment $before
}
