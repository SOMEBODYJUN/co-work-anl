# Windows PowerShell 5.1+, no profile/setup/global package changes.
$ErrorActionPreference = "Stop"
$entry = Join-Path $PSScriptRoot "workstation.py"
$python = "C:\Python314\python.exe"
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    $python = (Get-Command -Name python.exe -CommandType Application | Select-Object -First 1).Source
}
# Native Python invocation
# PS 5.1 can flatten a splatted --option=path with spaces. Build the Windows
# argument string directly, quoting every value using the C runtime rules.
$arguments = @("-I", "-X", "utf8", $entry)
if ($args.Count -eq 0) { $arguments += "doctor" } else { $arguments += $args }
$quoted = foreach ($argument in $arguments) {
    $value = ([string]$argument) -replace '(\\*)"', '$1$1\"'
    '"' + ($value -replace '(\\+)$', '$1$1') + '"'
}
$start = New-Object System.Diagnostics.ProcessStartInfo
$start.FileName = $python
$start.UseShellExecute = $false
$start.WorkingDirectory = $ExecutionContext.SessionState.Path.CurrentFileSystemLocation.ProviderPath
$start.Arguments = $quoted -join " "
$process = [System.Diagnostics.Process]::Start($start)
try {
    $process.WaitForExit()
    $result = $process.ExitCode
} finally {
    $process.Dispose()
}
exit $result
