# Windows PowerShell 5.1. Isolated acceptance with no AppX or Docker installation.
[CmdletBinding()]
param([string]$PayloadDir,[switch]$FetchForCi,[switch]$CheckPublishers)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
Set-StrictMode -Version 3.0
. (Join-Path $PSScriptRoot '..\..\scripts\lib\native.ps1')
if ($FetchForCi -and ($env:GITHUB_ACTIONS -ne 'true' -or $PayloadDir)) { throw 'Use a clean CI job.' }
if (-not $FetchForCi -and -not $PayloadDir) { throw 'Pass the directory of offline packages.' }
$scratch = Join-Path ([IO.Path]::GetTempPath()) ('工作站 test-' + [guid]::NewGuid().ToString('N'))
[IO.Directory]::CreateDirectory($scratch) | Out-Null
try {
    if ($FetchForCi) { $PayloadDir = $scratch }
    $PayloadDir = (Resolve-Path -LiteralPath $PayloadDir).ProviderPath
    $packageDirectory = Join-Path $scratch 'packages'
    $entries = @{}
    foreach ($pkg in (Get-NativePackage)) {
        if ($pkg.kind -notin @('zip','tgz')) { continue }
        $archive = Join-Path $PayloadDir $pkg.file
        if ($FetchForCi) {
            & curl.exe -q --fail --silent --show-error --location --proto '=https' --retry 3 --output $archive $pkg.url
            if ($LASTEXITCODE -ne 0) { throw "Failed to download $($pkg.id)" }
        }
        $entry = Expand-NativePortable $pkg $archive $packageDirectory
        if ((Resolve-NativePackage $pkg.id $packageDirectory) -ne $entry) { throw "Reuse failed for $($pkg.id)" }
        $entries[$pkg.id] = $entry
        Write-Output "Verified extraction and reuse of $($pkg.id) $($pkg.version)"
    }
    $badFile = Join-Path $scratch 'damaged.zip'
    [IO.File]::WriteAllText($badFile, 'synthetic damaged package')
    $failed = $false
    try { Expand-NativePortable (Get-NativePackage es) $badFile $packageDirectory }
    catch { if ($_.Exception.Message -like 'Missing or corrupt*') { $failed = $true } else { throw } }
    if (-not $failed) { throw 'Damaged package was accepted' }
    if ((Resolve-NativePackage es $packageDirectory) -ne $entries.es) { throw 'Existing installation damaged' }
    if ($env:OS -eq 'Windows_NT') {
        $resolved = Install-NativePackages -PayloadDir $PayloadDir -PackagesDir $packageDirectory -Ids @($entries.Keys) -Offline
        if ($resolved.Count -ne 10) { throw 'Expected ten installed portable tools.' }
        & $resolved.python -I -c 'import struct,sys,sqlite3,ssl; assert sys.version_info[:3]==(3,12,16) and struct.calcsize(chr(80))==8; print(sys.version)'
        if ($LASTEXITCODE -ne 0) { throw 'Python failed' }
        & $resolved.uv venv --offline --no-python-downloads --python $resolved.python (Join-Path $scratch 'my venv')
        if ($LASTEXITCODE -ne 0) { throw 'Offline uv environment failed' }
        & (Join-Path $scratch 'my venv\Scripts\python.exe') -I -c 'import sys; assert sys.prefix != sys.base_prefix'
        if ($LASTEXITCODE -ne 0) { throw 'Isolated interpreter test failed' }
        $nodeInfo = & $resolved.node -p 'JSON.stringify([process.version,process.arch])'
        if ($LASTEXITCODE -ne 0 -or $nodeInfo -notmatch 'v24\.24\.0.*x64') { throw 'Node version test failed.' }
        & (Join-Path (Split-Path $resolved.node) npm.cmd) --version
        if ($LASTEXITCODE -ne 0) { throw 'npm failed' }
        & $resolved.rclone version
        if ($LASTEXITCODE -ne 0) { throw 'rclone failed' }
        & $resolved.ripgrep -F 'synthetic damaged package' $badFile
        if ($LASTEXITCODE -ne 0) { throw 'ripgrep could not find the test line' }
    }
    if ($CheckPublishers) {
        foreach ($id in @('hermes','docker')) {
            $pkg = Get-NativePackage $id
            $archive = Join-Path $PayloadDir $pkg.file
            if ($FetchForCi) {
                & curl.exe -q --fail --silent --show-error --location --proto '=https' --retry 3 --output $archive $pkg.url
                if ($LASTEXITCODE -ne 0) { throw "Cannot fetch $id" }
            }
            if (-not (Test-NativeFile $archive $pkg.bytes $pkg.sha256)) { throw "Wrong hash for $id" }
            if ($id -eq 'hermes') { Assert-HermesManifest $archive $pkg; $subject='Nous Research Inc.' }
            else { $subject = $pkg.publisher }
            $sig = Get-AuthenticodeSignature -LiteralPath $archive
            if ($sig.Status -ne 'Valid' -or $sig.SignerCertificate.GetNameInfo('SimpleName',$false) -ne $subject) {
                throw "Signature error for $($id): $($sig.StatusMessage)"
            }
            Write-Output "Windows Authenticode verified $id $subject"
        }
    }
} finally {
    if ([IO.Directory]::Exists($scratch)) { [IO.Directory]::Delete($scratch,$true) }
}
