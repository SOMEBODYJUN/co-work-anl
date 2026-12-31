# Both Windows shortcuts and HarnessKit use this host launcher.
[CmdletBinding()]
param(
    [ValidateSet('harnesskit','status','handbook','monica','bookkeeping','trendradar','ocr','pygwalker',
        'art','pdf4qt','officecli','pandoc','colab','qlib','flow','notebook','notebooklm','drive',
        'gopeed','localsend','syncclipboard','scrcpy','everything','obsidian','hermes','es','ripgrep','rclone')]
    [string]$Id = 'harnesskit',
    [ValidateSet('open','stop','edit','refresh','history','pick','lab')]
    [string]$Action = 'open',
    [string]$File,
    [switch]$Headless
)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object Text.UTF8Encoding($false)
[Console]::OutputEncoding = $utf8
$OutputEncoding = $utf8
. (Join-Path $PSScriptRoot 'lib\runtime.ps1')
$state = Get-WorkstationState
$paths = $state.paths
if (-not [Environment]::Is64BitProcess -or (Get-Process -Id $PID).Path -ne $paths.Shell) {
    throw '请使用工作站目录内的 pp.cmd 从 Windows x64 宿主启动。'
}
if ($Id -eq 'status') {
    $state.steps | Format-Table Name,Status,Detail -Wrap -AutoSize
    return
}
if ($Id -eq 'handbook') {
    $manual = Join-Path $paths.Root 'docs\handbook\index.html'
    if (-not [IO.File]::Exists($manual)) { $manual = Split-Path $manual }
    Invoke-Item -LiteralPath $manual
    return
}
if ($File) {
    if ($Id -ne 'pygwalker') { throw '只有探索数据入口支持 -File。' }
    $File = (Resolve-Path -LiteralPath $File).ProviderPath
}
if ($Action -eq 'stop' -and $Id -notin @('monica','bookkeeping','trendradar','ocr','pygwalker','art')) {
    throw '请在原生应用中关闭该窗口。'
}
if ($Action -in @('edit','refresh','history') -and $Id -ne 'trendradar' -or
    $Action -eq 'lab' -and $Id -ne 'qlib' -or $Action -eq 'pick' -and $Id -ne 'pygwalker') {
    throw '此入口不支持该操作。'
}
$web = @{ flow='https://flow.google.com/'; notebook='https://colab.research.google.com/'
    notebooklm='https://notebooklm.google.com/'; drive='https://drive.google.com/' }
if ($web[$Id]) { [void][Diagnostics.Process]::Start($web[$Id]); return }
$inventory = [IO.File]::ReadAllText((Join-Path $env:LOCALAPPDATA 'PersonalProxy\launch.json')) | ConvertFrom-Json
$entry = $inventory.$Id
if (-not $entry -and $Action -ne 'stop' -and $Id -notin @('harnesskit','qlib','colab') -and
    -not ($Id -eq 'trendradar' -and $Action -in @('edit','history'))) {
    throw "此组件尚未装配完成，请用 pp.cmd -Id status 核对 $Id 的状态。"
}

function Invoke-Station([string[]]$Parameters) {
    & $paths.Python -I -B -X utf8 @Parameters
    if ($LASTEXITCODE -ne 0) { throw "工作站 $Id 操作未完成，退出码 $LASTEXITCODE。" }
}
$before = Get-LaunchEnvironment
try {
Set-WorkstationProcessEnvironment $paths
switch ($Id) {
    'harnesskit' {
        if (-not $paths.HarnessKit) { throw '请用 pp.cmd -Id status 核对 HarnessKit 装配情况。' }
        Start-Process -FilePath $paths.HarnessKit -WorkingDirectory (Split-Path $paths.HarnessKit)
    }
    'scrcpy' {
        & (Join-Path $paths.Root 'scripts\devices.ps1') -Action Mirror -Control -PackagesDir $paths.Packages
    }
    'hermes' { Start-Process -FilePath (Join-Path $env:SystemRoot 'explorer.exe') -ArgumentList $entry.path }
    { $_ -in @('es','ripgrep','rclone') } {
        $help = @{es='-help'; ripgrep='--help'; rclone='help'}
        & $entry.path $help[$Id]
    }
    { $_ -in @('ocr','pygwalker') } {
        if ($Action -eq 'pick') {
            Add-Type -AssemblyName System.Windows.Forms
            $dialog = New-Object Windows.Forms.OpenFileDialog
            $dialog.Filter = 'CSV & Parquet|*.csv;*.parquet'
            if ($dialog.ShowDialog() -ne 'OK') { return }
            $File = $dialog.FileName
            $Action = 'open'
        }
        Invoke-LocalView $Id $Action $paths -Source $File -Headless:$Headless
    }
    { $_ -in @('monica','bookkeeping','trendradar') } {
        $params = @((Join-Path $paths.Root 'stations\monica\station.py'), $Id, $Action,
            '--life', (Join-Path $paths.Personal 'Life'), '--packages', $paths.Packages, '--payloads', $paths.Payloads)
        if ($Headless) { $params += '--headless' }
        Invoke-Station $params
    }
    'art' {
        $verb = if ($Action -eq 'open') { 'edit' } else { 'stop' }
        Invoke-Station @((Join-Path $paths.Root 'stations\art\art.py'), $verb, '--assets', $paths.Payloads,
            '--packages', $paths.Packages, '--projects', (Join-Path $paths.Personal 'Projects\Art'))
    }
    { $_ -in @('officecli','pandoc','pdf4qt','colab','qlib') } {
        $params = @((Join-Path $paths.Root 'stations\learning\entry.py'), '--home', (Join-Path $paths.Personal 'Study'),
            '--assets', $paths.Payloads, '--packages', $paths.Packages,
            '--config-root', $paths.Config, $Id)
        if ($Id -eq 'colab' -and $paths.Distro) {
            $params = @($params[0], '--distro', $paths.Distro) + $params[1..($params.Length-1)]
        }
        if ($Action -eq 'lab') { $params += 'lab' }
        Invoke-Station $params
    }
    default { Start-Process -FilePath $entry.path -WorkingDirectory (Split-Path $entry.path) }
}
} finally { Restore-LaunchEnvironment $before }
