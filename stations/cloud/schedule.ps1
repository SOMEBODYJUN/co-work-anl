# Windows PowerShell 5.1. Run from the installed copy. No PATH or profile changes.
[CmdletBinding()]
param(
    [ValidateSet('Setup','Authorize','Enable','Disable','Preview','Run','Status','Quota','Open','NewTask','Merge','Restore')]
    [string]$Action = 'Status',
    [string]$Python,
    [string]$Rclone,
    [string]$Exchange = 'D:\Personal\Inbox\CloudExchange',
    [string]$ClientJson,
    [string]$Name
)
$ErrorActionPreference = 'Stop'
$folder = Join-Path $env:LOCALAPPDATA 'PersonalProxy\cloud'
$settings = Join-Path $folder 'sync.json'
$scriptFile = Join-Path $PSScriptRoot 'sync.py'
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$taskName = 'PersonalProxy-CloudExchange-' + $identity.User.Value
$description = 'Personal Proxy | Selective Drive exchange | ' + $identity.User.Value

function Invoke-Exchange {
    param([string[]]$Parameters, [switch]$AllowReview)
    & $Python -I -X utf8 $scriptFile --config $settings --rclone $Rclone @Parameters
    if ($LASTEXITCODE -eq 2 -and $AllowReview) {
        Write-Warning '有冲突或被拦截的文件。请核对预览、交接区和 .merge 中的待合并副本。'
    } elseif ($LASTEXITCODE -ne 0) {
        throw '交接操作未完成。请按上面的提示检查后重试。'
    }
}

function Get-ExchangeTask {
    $task = Get-ScheduledTask -TaskPath '\' -TaskName $taskName -ErrorAction SilentlyContinue
    if ($task -and $task.Description -ne $description) {
        throw '检测到同名非托管任务，保留不动。'
    }
    return $task
}

function Set-ExchangeTask {
    param([bool]$Enabled)
    if (($Python + $Rclone + $scriptFile + $settings) -match '["%\r\n]') {
        throw '计划任务路径中不能有引号、百分号或换行。'
    }
    $launch = '-I -X utf8 "' + $scriptFile + '" --config "' + $settings + '" --rclone "' + $Rclone + '" due'
    $program = New-ScheduledTaskAction -Execute $Python -Argument $launch -WorkingDirectory $PSScriptRoot
    $user = New-ScheduledTaskPrincipal -UserId $identity.Name -LogonType Interactive -RunLevel Limited
    $triggers = @(
        New-ScheduledTaskTrigger -Daily -At ([DateTime]::Today.AddHours(9))
        New-ScheduledTaskTrigger -AtLogOn -User $identity.Name
    )
    $options = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew `
        -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
        -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 5) -Disable:(-not $Enabled)
    Register-ScheduledTask -TaskPath '\' -TaskName $taskName -Description $description -Action $program `
        -Trigger $triggers -Principal $user -Settings $options -Force | Out-Null
    $check = Get-ExchangeTask
    if (-not $check -or $check.Triggers.Count -ne 2 -or $check.Settings.Enabled -ne $Enabled) {
        throw '无法核对每日和登录触发器，请检查本机任务计划程序。'
    }
}

if ($Action -eq 'Setup') {
    if (-not ($Python -and $Rclone) -or $Python -notmatch '^[a-zA-Z]:\\' -or $Rclone -notmatch '^[a-zA-Z]:\\') {
        throw '装配需要宿主 Python 与 rclone 的绝对路径。'
    }
    $existing = Get-ExchangeTask
    Invoke-Exchange -Parameters @('setup','--local',$Exchange)
    $cfg = [IO.File]::ReadAllText($settings) | ConvertFrom-Json
    Set-ExchangeTask -Enabled ([bool]($cfg.folder -and $existing -and $existing.Settings.Enabled))
    return
}
if (-not (Test-Path -LiteralPath $settings -PathType Leaf)) { throw '请先用统一装配入口配置云本交接。' }
$cfg = [IO.File]::ReadAllText($settings) | ConvertFrom-Json
$Python = $cfg.python
$Rclone = $cfg.rclone

switch ($Action) {
    'Authorize' {
        if (-not $ClientJson) {
            Add-Type -AssemblyName System.Windows.Forms
            $dialog = New-Object System.Windows.Forms.OpenFileDialog
            $dialog.Title = '选择本人 Google OAuth 桌面客户端 JSON（只在本机读取）'
            $dialog.Filter = 'OAuth JSON (*.json)|*.json'
            if ($dialog.ShowDialog() -ne 'OK') { return }
            $ClientJson = $dialog.FileName
        }
        Invoke-Exchange -Parameters @('authorize','--client-json',$ClientJson)
        $existing = Get-ExchangeTask
        Set-ExchangeTask -Enabled $true
        Invoke-Exchange -Parameters @('due') -AllowReview
    }
    'Enable' {
        if (-not $cfg.folder) { throw '请先用 Authorize 完成本人的 Drive 授权。' }
        $existing = Get-ExchangeTask
        Set-ExchangeTask -Enabled $true
        Invoke-Exchange -Parameters @('due') -AllowReview
    }
    'Disable' {
        if (Get-ExchangeTask) {
            Disable-ScheduledTask -TaskPath '\' -TaskName $taskName | Out-Null
        }
        Write-Host '已停止后续自动触发。在途操作处理完后自行退出。'
    }
    'Status' {
        Invoke-Exchange -Parameters @('status')
        $task = Get-ExchangeTask
        if ($task) {
            Write-Host ('本机任务 {0}   {1}' -f $task.TaskName, $task.State)
            $info = Get-ScheduledTaskInfo -TaskPath '\' -TaskName $taskName
            if ($task.Settings.Enabled -and $info.NextRunTime) {
                Write-Host ('下次定时触发 {0}' -f $info.NextRunTime.ToString('o'))
            }
            Write-Host ('上次计划程序返回值 {0}' -f $info.LastTaskResult)
        } else {
            Write-Host '尚未注册每日任务。'
        }
    }
    'Open' {
        Invoke-Exchange -Parameters @('validate')
        Invoke-Item -LiteralPath $cfg.local
    }
    'NewTask' {
        Invoke-Exchange -Parameters @('validate')
        # A draft is never eligible until reviewed, completed and explicitly renamed.
        $draft = Join-Path $cfg.local ('草稿-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '.md')
        [IO.File]::Copy((Join-Path $PSScriptRoot 'handoff.md'), $draft, $false)
        & (Join-Path $env:SystemRoot 'System32\notepad.exe') $draft
    }
    { $_ -in @('Merge','Restore') } {
        if (-not $Name) { throw '请用 -Name 指定预览中一个完整的文件名。' }
        Invoke-Exchange -Parameters @($Action.ToLowerInvariant(),'--name',$Name)
    }
    default { Invoke-Exchange -Parameters @($Action.ToLowerInvariant()) -AllowReview }
}
