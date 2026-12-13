#requires -Version 7.0
# Runs only on a disposable Windows test user. Does not start a VM.
[CmdletBinding()]
param([Parameter(Mandatory)][string]$Installer, [switch]$RequireSignedQemu, [switch]$RequireCodexSandboxPreview)
. (Join-Path $PSScriptRoot 'windows-common.ps1')
if (-not $IsWindows) { throw 'Installation smoke tests must run on Windows.' }
$target = Join-Path $env:LOCALAPPDATA ('Programs/Cage-test-' + [guid]::NewGuid().ToString('N'))
$savedKey = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeCage'
if (Test-Path $savedKey) { throw 'Use a disposable Windows user without an existing Codex Cage installation.' }
$fixture = Join-Path $PSScriptRoot 'personal-data-fixture.mjs'
$manifest = Join-Path ([IO.Path]::GetTempPath()) ('cage-personal-data-' + [guid]::NewGuid().ToString('N') + '.json')
Invoke-BuildTool 'node' @($fixture, 'seed', $env:USERPROFILE, $manifest)
function Assert-PersonalData {
    Invoke-BuildTool 'node' @($fixture, 'verify', $env:USERPROFILE, $manifest)
}
function Run-Installer {
    param([switch]$Update, [int]$ExpectedExitCode = 0, [string[]]$ShortcutOptions = @())
    $installationReport = Join-Path (Get-WindowsWorkbenchTestBase) ('cage-smoke-installation-' + [guid]::NewGuid().ToString('N') + '.json')
    $arguments = @('/S', ('/DIAGNOSTICS="' + $installationReport + '"'))
    if ($Update) { $arguments += '/UPDATE' }
    $arguments += $ShortcutOptions
    $arguments += "/D=$target"
    $process = Start-Process -FilePath $Installer -ArgumentList $arguments -PassThru
    if (-not $process.WaitForExit(300000)) { throw 'Installer exceeded five minutes.' }
    if ($process.ExitCode -ne $ExpectedExitCode) {
        foreach ($path in @($installationReport, "$installationReport.helper.json")) {
            try {
                if ((Test-Path -LiteralPath $path -PathType Leaf) -and (Get-Item -LiteralPath $path).Length -le 8192) {
                    $value = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json -AsHashtable
                    $safe = @{phase = $value['phase']; status = $value['status']; helperExit = $value['helperExit']; operation = $value['operation']; pointerSize = $value['pointerSize']}
                    if ($value['errors']) { $safe.errors = @($value['errors'] | Select-Object -First 4 | ForEach-Object { @{type = $_['type']; hresult = $_['hresult']} }) }
                    Write-Host ('Cage installer diagnostic: ' + ($safe | ConvertTo-Json -Depth 4 -Compress))
                }
            } catch { Write-Warning 'The bounded installer diagnostic could not be read.' }
        }
        throw "Installer returned $($process.ExitCode), expected $ExpectedExitCode"
    }
}
function Run-Uninstaller([string]$Directory) {
    $report = Join-Path (Get-WindowsWorkbenchTestBase) ('cage-smoke-installation-uninstall-' + [guid]::NewGuid().ToString('N') + '.json')
    $arguments = @('/S', ('/DIAGNOSTICS="' + $report + '"'))
    $process = Start-Process -FilePath (Join-Path $Directory 'Uninstall.exe') -ArgumentList $arguments -PassThru
    try {
        if (-not $process.WaitForExit(120000) -or $process.ExitCode -ne 0) { throw 'Uninstall launcher failed.' }
    } finally { $process.Dispose() }
    # The TEMP worker can remove the directory before it touches the shared
    # shortcuts and registration. Wait for its final report in both cases.
    $deadline = [DateTime]::UtcNow.AddSeconds(120)
    while ([DateTime]::UtcNow -lt $deadline) {
        Start-Sleep -Milliseconds 200
        if (-not (Test-Path -LiteralPath $report -PathType Leaf)) { continue }
        if ((Get-Item -LiteralPath $report).Length -gt 8192) { throw 'Uninstall diagnostic exceeds the size limit.' }
        try { $result = Get-Content -LiteralPath $report -Raw | ConvertFrom-Json -AsHashtable }
        catch { continue } # NSIS rewrites the report at each phase.
        if (-not $result) { continue }
        if ($result['status'] -eq 'failed') { throw "Uninstall failed at $($result['phase']) with helper exit $($result['helperExit'])." }
        if ($result['status'] -eq 'success' -and $result['phase'] -eq 'completed') { return }
    }
    throw 'Uninstall did not report completion within two minutes.'
}
$desktopShortcut = Join-Path ([Environment]::GetFolderPath('DesktopDirectory')) 'Codex Cage.lnk'
$startMenuDirectory = Join-Path ([Environment]::GetFolderPath('Programs')) 'Codex Cage'
function Assert-Shortcuts {
    param([bool]$Desktop, [bool]$StartMenu)
    if ($Desktop -or $StartMenu) { $shell = New-Object -ComObject WScript.Shell }
    if ((Test-Path -LiteralPath $desktopShortcut) -ne $Desktop) { throw 'Desktop shortcut differs from the installer selection.' }
    $links = @{ 'Codex Cage.lnk' = 'Cage.exe'; 'Uninstall Codex Cage.lnk' = 'Uninstall.exe' }
    foreach ($name in $links.Keys) {
        $path = Join-Path $startMenuDirectory $name
        if ((Test-Path -LiteralPath $path) -ne $StartMenu) { throw "Start menu shortcut differs from the installer selection: $name" }
        if ($StartMenu -and $shell.CreateShortcut($path).TargetPath -ne (Join-Path $target $links[$name])) { throw "Start menu shortcut targets a different installation: $name" }
    }
    if ($Desktop) {
        if ($shell.CreateShortcut($desktopShortcut).TargetPath -ne (Join-Path $target 'Cage.exe')) { throw 'Desktop shortcut targets a different installation.' }
    }
}
# Cover the directory-picker path where the user creates an empty folder first.
New-Item -ItemType Directory -Path $target | Out-Null
# Leave a first installation interrupted just after prepare. The packaged
# installer must retire only its receipt, then unpack the real application.
$abandoned = "$target-interrupted"
$receipt = "$target.cage-installation.json"
New-Item -ItemType Directory -Path $abandoned | Out-Null
$identity = Join-Path $abandoned 'Cage.install-id'
[IO.File]::WriteAllText($identity, 'io.github.lee-xeo.claude-cage')
[IO.File]::WriteAllText((Join-Path $abandoned 'Uninstall.exe'), 'interrupted fixture')
$entry = @{path = 'Cage.install-id'; sha256 = (Get-FileHash -LiteralPath $identity).Hash}
@{version = 1; files = @($entry)} | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $abandoned 'Cage.install-files.json')
Invoke-BuildTool (Join-Path $env:SystemRoot 'SysWOW64/WindowsPowerShell/v1.0/powershell.exe') @(
    '-NoProfile','-ExecutionPolicy','Bypass','-File',(Join-Path $PSScriptRoot '../packaging/windows/installation-files.ps1'),
    '-Operation','prepare','-Source',$target,'-Target',$abandoned,'-Receipt',$receipt,'-KeepInPlace','CageData')
if (!(Test-Path -LiteralPath $receipt -PathType Leaf)) { throw 'The interrupted installation did not record its transaction.' }
Run-Installer
if ((Test-Path -LiteralPath $receipt) -or [IO.File]::ReadAllText((Join-Path $abandoned 'Uninstall.exe')) -cne 'interrupted fixture') {
    throw 'The installer failed to retire an interrupted first installation or changed its stage.'
}
Remove-Item -LiteralPath $abandoned -Recurse
Assert-PersonalData
Assert-Shortcuts $true $true
if (-not (Test-Path -LiteralPath (Join-Path $target 'Cage.exe'))) { throw 'Installer did not create Cage.exe.' }
if ($RequireCodexSandboxPreview -and -not (Test-Path -LiteralPath (Join-Path $target 'resources/codex-sandbox-preview') -PathType Leaf)) {
    throw 'Installed app is missing the Codex sandbox update channel marker.'
}
foreach ($file in @('new-windows-guest.ps1', 'windows-guest-media.ps1', 'install-guest-powershell.cmd', 'publish-windows-component-manifest.ps1')) {
    if (!(Test-Path -LiteralPath (Join-Path $target "resources/guest-os/$file") -PathType Leaf)) {
        throw "Installed app is missing a Windows guest setup file: $file"
    }
}
$phoneImports = @'
import { pathToFileURL } from 'node:url';
import { join } from 'node:path';
for (const file of ['windows-phone-browser.mjs', 'modules/browser-phone.mjs'])
  await import(pathToFileURL(join(process.argv[1], file)));
'@
Invoke-BuildTool 'node' @('--input-type=module', '--eval', $phoneImports, (Join-Path $target 'resources/guest-os/payload'))
Invoke-BuildTool (Join-Path $target 'resources/cage.exe') @('--help')
Invoke-BuildTool (Join-Path $target 'resources/cage.exe') @('verify-vm-assets')
Invoke-BuildTool (Join-Path $target 'resources/cage.exe') @('verify-web-assets')
Invoke-BuildTool (Join-Path $target 'resources/mihomo.exe') @('-v')
$qemu = Join-Path $target 'resources/runtime/qemu'
if ($RequireSignedQemu) {
    foreach ($file in (Get-WindowsQemuBinaries $qemu)) { Assert-CageReleaseSignature $file.FullName }
}
Assert-WindowsQemuRuntime $qemu -Firmware
Invoke-BuildTool (Join-Path $target 'resources/runtime/openssh/ssh.exe') @('-V')
# Use the same isolated profile, process lifetime and retained diagnostics as
# build acceptance. The pre-existing default profile holds preservation markers.
Assert-WindowsWorkbench -AppDirectory $target
Assert-PersonalData
# A locked installed executable must fail before replacing the installation.
$before = (Get-FileHash -LiteralPath (Join-Path $target 'Cage.exe') -Algorithm SHA256).Hash
$locked = [IO.File]::Open((Join-Path $target 'Cage.exe'), [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
try { Run-Installer -Update -ExpectedExitCode 2 } finally { $locked.Dispose() }
Assert-PersonalData
if ((Get-FileHash -LiteralPath (Join-Path $target 'Cage.exe') -Algorithm SHA256).Hash -ne $before) { throw 'Failed update replaced the existing application.' }
# Reinstall through the real atomic replacement path. User data must survive.
Run-Installer -Update
Assert-PersonalData
Assert-Shortcuts $true $true
Run-Installer -Update -ShortcutOptions @('/DESKTOPSHORTCUT=0', '/STARTMENUSHORTCUT=0')
Assert-Shortcuts $false $false
Run-Installer -Update
Assert-Shortcuts $false $false
Run-Installer -Update -ShortcutOptions @('/DESKTOPSHORTCUT=1', '/STARTMENUSHORTCUT=0')
Assert-Shortcuts $true $false
Run-Installer -Update -ShortcutOptions @('/DESKTOPSHORTCUT=0', '/STARTMENUSHORTCUT=1')
Assert-Shortcuts $false $true
# Retain a minimal older copy with the real uninstaller and its matching
# manifest. The next installation owns the per-user registration and shortcuts.
$previousTarget = "$target-previous"
New-Item -ItemType Directory -Path $previousTarget | Out-Null
foreach ($name in @('Cage.install-id', 'Cage.install-files.json', 'Cage.exe', 'Uninstall.exe')) {
    Copy-Item -LiteralPath (Join-Path $target $name) -Destination $previousTarget
}
Run-Installer -Update -ShortcutOptions @('/DESKTOPSHORTCUT=1', '/STARTMENUSHORTCUT=1')
Assert-Shortcuts $true $true
Assert-PersonalData
Run-Uninstaller $previousTarget
if (Test-Path -LiteralPath $previousTarget) { throw 'Uninstall left the previous installation behind.' }
$registration = Get-ItemProperty -LiteralPath $savedKey
if ($registration.InstallLocation -ne $target -or $registration.UninstallString -ne ('"' + (Join-Path $target 'Uninstall.exe') + '"') -or
    $registration.DesktopShortcut -ne 1 -or $registration.StartMenuShortcuts -ne 1) { throw 'Uninstall changed the current installation registration.' }
if (-not (Test-Path -LiteralPath (Join-Path $target 'Cage.exe') -PathType Leaf)) { throw 'Uninstall removed the current application.' }
Assert-Shortcuts $true $true
# The registered path may differ only in case and a trailing separator.
Set-ItemProperty -LiteralPath $savedKey -Name InstallLocation -Value ($target.ToUpperInvariant() + '\')
Run-Uninstaller $target
if (Test-Path -LiteralPath (Join-Path $target 'Cage.exe')) { throw 'Uninstall left Cage.exe behind.' }
if (Test-Path -LiteralPath (Join-Path $target 'Uninstall.exe')) { throw 'Uninstall left its launcher behind.' }
if (Test-Path -LiteralPath $target) { throw 'Uninstall left packaged files or directories that would block installation into the same folder.' }
if (Test-Path $savedKey) { throw 'Uninstall left the Codex Cage registration behind.' }
Assert-PersonalData
Assert-Shortcuts $false $false
Write-Host 'Install, WebView2 workbench, reinstall, uninstall and user-data preservation passed. VM startup was not tested.'
