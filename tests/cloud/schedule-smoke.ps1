# Register the actual task only on an ephemeral Windows runner. No cloud accounts.
param([string]$Python, [string]$Rclone)
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or -not $env:RUNNER_TEMP) { throw 'Ephemeral runner required' }
$task = 'PersonalProxy-CloudExchange-' + [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
if (Get-ScheduledTask -TaskPath '\' -TaskName $task -ErrorAction SilentlyContinue) { throw 'Existing task' }
$root = Join-Path $env:RUNNER_TEMP '中文 交接验收'
$env:LOCALAPPDATA = Join-Path $root '本机状态'
[IO.Directory]::CreateDirectory($root) | Out-Null
$dir = Join-Path $root '脚本 副本'
Copy-Item -LiteralPath (Join-Path $PSScriptRoot '..\..\stations\cloud') -Destination $dir -Recurse
$script = Join-Path $dir 'schedule.ps1'
$local = Join-Path $root '本地\CloudExchange'
$peer = Join-Path $root '远端\CloudExchange'
$config = Join-Path $env:LOCALAPPDATA 'PersonalProxy\cloud\sync.json'
try {
    1..2 | ForEach-Object { & $script -Action Setup -Python $Python -Rclone $Rclone -Exchange $local }
    & $script -Action Status
    $registered = Get-ScheduledTask -TaskPath '\' -TaskName $task
    if ($registered.Settings.Enabled -or $registered.Triggers.Count -ne 2) { throw 'Bad triggers or default state' }
    if (-not $registered.Settings.StartWhenAvailable -or $registered.Settings.MultipleInstances -ne 'IgnoreNew') {
        throw 'Startup or overlap settings incorrect'
    }
    # Replace only this runner's unauthorised empty configuration with a test pair.
    Move-Item -LiteralPath $config -Destination (Join-Path $root 'original.json')
    & $Python -I -X utf8 (Join-Path $dir 'sync.py') --config $config --rclone $Rclone setup --local $local --peer $peer
    if ($LASTEXITCODE -ne 0) { throw 'Pair setup failed' }
    $name = 'task-公开 资料.md'
    [IO.File]::WriteAllText((Join-Path $local $name),'synthetic')
    & $script -Action Preview
    if (Test-Path -LiteralPath (Join-Path $peer $name)) { throw 'Preview changed endpoint' }
    # Launch the exact executable, arguments and working directory returned by Task Scheduler.
    $action = $registered.Actions[0]
    $p = Start-Process -FilePath $action.Execute -ArgumentList $action.Arguments -WorkingDirectory $action.WorkingDirectory -PassThru -Wait
    if ($p.ExitCode -ne 0 -or [IO.File]::ReadAllText((Join-Path $peer $name)) -ne 'synthetic') {
        throw 'Registered daily action did not transfer sample'
    }
    [IO.File]::WriteAllText((Join-Path $peer $name),'returned')
    & $script -Action Run
    if ([IO.File]::ReadAllText((Join-Path $local $name)) -ne 'returned') { throw 'Manual return failed' }
    & $script -Action Disable
} finally {
    if (Get-ScheduledTask -TaskPath '\' -TaskName $task -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskPath '\' -TaskName $task -Confirm:$false
    }
}
