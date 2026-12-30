# Windows PowerShell 5.1+, no profile/setup/global package changes.
$ErrorActionPreference = "Stop"
$entry = Join-Path $PSScriptRoot "workstation.py"
$python = "C:\Python314\python.exe"
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    $python = (Get-Command -Name python.exe -CommandType Application | Select-Object -First 1).Source
}
if ($args.Count -eq 0) { $args = @("doctor") }
& $python -I -X utf8 $entry @args
exit $LASTEXITCODE
