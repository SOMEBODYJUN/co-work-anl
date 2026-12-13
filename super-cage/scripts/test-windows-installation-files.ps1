#requires -Version 5.1
param([string]$HelperShell = (Get-Process -Id $PID).Path, [switch]$InstallerSmoke)
$ErrorActionPreference = 'Stop'
$helper = Join-Path $PSScriptRoot '../packaging/windows/installation-files.ps1'
$root = Join-Path ([IO.Path]::GetTempPath()) ('cage-install-files-' + [guid]::NewGuid().ToString('N'))
$checks = 0
$windows = $env:OS -eq 'Windows_NT'
function Check([bool]$Value, [string]$Message) {
    if (!$Value) { throw $Message }
    $script:checks++
}
function Write-File([string]$Path, [string]$Value) {
    [IO.Directory]::CreateDirectory((Split-Path $Path -Parent)) | Out-Null
    [IO.File]::WriteAllText($Path, $Value)
}
function New-FileLink([string]$Path, [string]$Target) {
    if ($windows) {
        & cmd.exe /c mklink $Path.Replace('/', '\') $Target.Replace('/', '\') | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated file link fixture.' }
    } else { [IO.File]::CreateSymbolicLink($Path, $Target) | Out-Null }
}
function Read-Link([string]$Path) {
    $entry = Get-Item -LiteralPath $Path -Force
    if ($windows) { return ([string]@($entry.Target)[0]).Replace('\', '/') }
    return $entry.LinkTarget
}
function Remove-TestTree([string]$Path) {
    foreach ($entry in Get-ChildItem -LiteralPath $Path -Force) {
        if (!$windows -and $entry.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            [IO.File]::Delete($entry.FullName)
        } elseif ($entry.Attributes -band [IO.FileAttributes]::Directory) {
            if (!($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) { Remove-TestTree $entry.FullName }
            [IO.Directory]::Delete($entry.FullName)
        } else { [IO.File]::Delete($entry.FullName) }
    }
}
function App([string]$Path, [string]$Version) {
    Write-File (Join-Path $Path 'Cage.install-id') 'io.github.lee-xeo.claude-cage'
    Write-File (Join-Path $Path 'program.txt') $Version
    Write-File (Join-Path $Path 'resources/customizable.txt') ('default-' + $Version)
    Write-File (Join-Path $Path 'Uninstall.exe') ('uninstaller-' + $Version)
    $files = @(Get-ChildItem -LiteralPath $Path -File -Recurse | ForEach-Object {
        @{path = $_.FullName.Substring($Path.TrimEnd('\','/').Length + 1).Replace('\', '/'); sha256 = (Get-FileHash $_.FullName).Hash.ToLowerInvariant()}
    })
    @{version = 1; files = $files} | ConvertTo-Json -Depth 4 | Set-Content (Join-Path $Path 'Cage.install-files.json')
}
function Invoke-Helper([string[]]$Arguments, [int]$Expected = 0, [switch]$WithoutFileHash) {
    $entry = $helper
    if ($WithoutFileHash) {
        $entry = Join-Path $root 'helper-without-filehash.ps1'
        Write-File $entry @'
$ErrorActionPreference = 'Stop'
function global:Get-FileHash { throw [Management.Automation.CommandNotFoundException]::new('Get-FileHash is intentionally unavailable in this native helper fixture.') }
$remaining = @($args | Select-Object -Skip 1)
& $args[0] @remaining
'@
        $Arguments = @($helper) + $Arguments
    }
    try {
        $ErrorActionPreference = 'Continue'
        $output = & $HelperShell -NoProfile -File $entry @Arguments 2>&1 | Out-String
    } finally { $ErrorActionPreference = 'Stop' }
    if ($LASTEXITCODE -ne $Expected) { throw "Helper returned $LASTEXITCODE, expected $Expected. $output" }
}
function Prepare([string]$Old, [string]$Stage, [string]$Receipt) {
    Invoke-Helper @('-Operation','prepare','-Source',$Old,'-Target',$Stage,'-Receipt',$Receipt,'-Backup',($Old+'-backup'))
}
function Commit([string]$Old, [string]$Stage, [string]$Receipt) {
    $backup = $Old + '-backup'
    [IO.Directory]::Move($Old, $backup)
    Invoke-Helper @('-Operation','move','-Source',$backup,'-Target',$Stage,'-Receipt',$Receipt)
    [IO.Directory]::Move($Stage, $Old)
    Invoke-Helper @('-Operation','cleanup','-Source',$backup,'-Target',$Old,'-Receipt',$Receipt)
    return $backup
}
function Test-InstallerTransaction {
    if (!$windows -or $PSVersionTable.PSVersion.Major -lt 7) { throw 'The optional NSIS fixture requires PowerShell 7 on a disposable Windows user.' }
    $key = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\ClaudeCage'
    $desktop = Join-Path ([Environment]::GetFolderPath('DesktopDirectory')) 'Codex Cage.lnk'
    $menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Codex Cage'
    # The installer also removes the shortcuts named before the Codex Cage rename.
    $legacy = @((Join-Path ([Environment]::GetFolderPath('DesktopDirectory')) 'Cage.lnk'), (Join-Path ([Environment]::GetFolderPath('Programs')) 'Cage'))
    if ((Test-Path $key) -or (Test-Path -LiteralPath $desktop) -or (Test-Path -LiteralPath $menu) -or @($legacy | Where-Object { Test-Path -LiteralPath $_ }).Count) { throw 'The NSIS fixture refuses an existing Codex Cage registration or shortcuts.' }
    $runtime = $false
    foreach ($hive in @([Microsoft.Win32.RegistryHive]::LocalMachine, [Microsoft.Win32.RegistryHive]::CurrentUser)) {
        $base = [Microsoft.Win32.RegistryKey]::OpenBaseKey($hive, [Microsoft.Win32.RegistryView]::Registry32)
        $client = $base.OpenSubKey('SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}')
        try { if ($client -and [string]$client.GetValue('pv') -notin @('','0.0.0.0')) { $runtime = $true } }
        finally { if ($client) { $client.Dispose() }; $base.Dispose() }
    }
    if (!$runtime) { Write-Output 'SKIP: quick NSIS transaction needs an existing WebView2 runtime; full installer acceptance is still required.'; return }
    $scenario = Join-Path $root 'nsis-transaction'; $app = Join-Path $scenario 'payload'; $target = Join-Path $scenario 'empty target'
    $setup = Join-Path $scenario 'fixture-setup.exe'
    $reportBase = if ($env:RUNNER_TEMP) { $env:RUNNER_TEMP } else { [IO.Path]::GetTempPath() }
    $report = Join-Path $reportBase ('cage-smoke-installation-fixture-' + [guid]::NewGuid().ToString('N') + '.json')
    Write-File (Join-Path $app 'LICENSE.txt') 'Compile-only text payload; no Cage application or VM.'
    # Stands in for the installed program while the installer asks it to leave.
    [IO.Directory]::CreateDirectory((Join-Path $app 'resources')) | Out-Null
    & (Join-Path $env:SystemRoot 'Microsoft.NET\Framework64\v4.0.30319\csc.exe') /nologo /target:exe "/out:$app\resources\cage.exe" (Join-Path $PSScriptRoot 'windows-stop-fixture.cs') | Out-Host
    if ($LASTEXITCODE -ne 0) { throw 'The fixture program did not compile.' }
    $stopState = Join-Path $scenario 'stop-state'
    [IO.Directory]::CreateDirectory($stopState) | Out-Null
    App $app 'fixture'
    $version = (Get-Content (Join-Path $PSScriptRoot '../VERSION') -Raw).Trim()
    & (Get-Command makensis.exe -ErrorAction Stop).Source /V2 /INPUTCHARSET UTF8 "/DAPP_DIR=$app" "/DVERSION=$version" "/DVERSION_NUMERIC=$(($version -split '-')[0]).0" "/DFILE_MANIFEST=$app\Cage.install-files.json" "/DOUTPUT_FILE=$setup" (Join-Path $PSScriptRoot '../packaging/windows/Cage.nsi')
    if ($LASTEXITCODE -ne 0) { throw 'The production NSIS fixture did not compile.' }
    function Run-Fixture([string]$Executable, [string[]]$Arguments, [int]$Expected = 0, [int]$Seconds = 30) {
        $process = Start-Process -FilePath $Executable -ArgumentList $Arguments -PassThru
        try {
            if (!$process.WaitForExit($Seconds * 1000)) { $process.Kill($true); $process.WaitForExit(); throw "The owned NSIS fixture exceeded $Seconds seconds." }
            if ($process.ExitCode -ne $Expected) {
                foreach ($path in @($report, "$report.helper.json", "$report.uninstall.json", "$report.uninstall.json.helper.json")) {
                    if ((Test-Path -LiteralPath $path) -and (Get-Item -LiteralPath $path).Length -le 8192) { Write-Output ('Quick NSIS diagnostic: ' + (Get-Content -LiteralPath $path -Raw)) }
                }
                throw "The NSIS fixture returned $($process.ExitCode)."
            }
        } finally { $process.Dispose() }
    }
    function Start-Controller([string]$Answer) {
        Get-ChildItem -LiteralPath $stopState -File | Remove-Item
        Write-File (Join-Path $stopState 'answer') $Answer
        $process = Start-Process -FilePath (Join-Path $target 'resources/cage.exe') -ArgumentList 'serve' -WorkingDirectory $stopState -WindowStyle Hidden -PassThru
        $null = $process.Handle
        for ($i = 0; $i -lt 200 -and !(Test-Path -LiteralPath (Join-Path $stopState 'serving')); $i++) { Start-Sleep -Milliseconds 50 }
        Check (Test-Path -LiteralPath (Join-Path $stopState 'serving')) 'The fixture controller did not start.'
        return $process
    }
    $update = @('/S','/UPDATE','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$target")
    $savedStop = @{CLAUDE_CAGE_CONFIG = $env:CLAUDE_CAGE_CONFIG; CAGE_STOP_FIXTURE = $env:CAGE_STOP_FIXTURE}
    $env:CLAUDE_CAGE_CONFIG = Join-Path $scenario 'stop-profile/config.json'
    $env:CAGE_STOP_FIXTURE = $stopState
    $controller = $null
    try {
        [IO.Directory]::CreateDirectory($target) | Out-Null
        # A process whose working directory is the empty destination keeps
        # Windows from removing it before the atomic first-install rename.
        $previousDirectory = [IO.Directory]::GetCurrentDirectory()
        try {
            [IO.Directory]::SetCurrentDirectory($target)
            Run-Fixture $setup @('/S','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$target") 2
        } finally { [IO.Directory]::SetCurrentDirectory($previousDirectory) }
        Check ((Get-Content -LiteralPath $report -Raw | ConvertFrom-Json).phase -eq 'publishing_application') 'NSIS failed before reaching the locked destination.'
        Check (!(Test-Path -LiteralPath ($target + '.cage-installation.json'))) 'NSIS blocked retry after a failed first-install rename.'
        Check (!(Test-Path $key) -and !(Test-Path -LiteralPath (Join-Path $target 'program.txt'))) 'NSIS published a blocked first installation.'
        # Stop at the exact on-disk state after prepare, before NSIS renames
        # the stage. A new installer must publish its own payload on retry.
        $abandoned = Join-Path $scenario 'abandoned stage'
        App $abandoned 'interrupted'
        Invoke-Helper @('-Operation','prepare','-Source',$target,'-Target',$abandoned,'-Receipt',($target + '.cage-installation.json'),'-KeepInPlace','CageData')
        Run-Fixture $setup @('/S','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$target")
        Check ((Get-Content (Join-Path $target 'program.txt') -Raw) -eq 'fixture') 'NSIS did not publish its text payload.'
        Check ((Get-Content (Join-Path $abandoned 'program.txt') -Raw) -eq 'interrupted') 'NSIS changed the stage of an interrupted first installation.'
        Check (!(Test-Path -LiteralPath ($target + '.cage-installation.json'))) 'NSIS left the first-install receipt unfinished.'
        Check ((Get-ItemProperty $key).InstallLocation -eq $target) 'NSIS registered a different fixture target.'
        # Quitting Codex Cage keeps its controller. An idle one leaves when the
        # installer asks, so the update is not refused.
        $controller = Start-Controller '{"status":"prepared"}'
        Run-Fixture $setup $update -Seconds 120
        Check ($controller.HasExited) 'The update replaced a running controller.'
        Check ((Get-Content -LiteralPath (Join-Path $stopState 'handoffs') -Raw).Trim() -eq ('prepare-update --json|' + $env:CLAUDE_CAGE_CONFIG)) 'The installer did not use the plain update handoff exactly once.'
        # A controller with work refuses, and so does the silent installer.
        $controller = Start-Controller '{"status":"stop_required","message":"busy"}'
        Run-Fixture $setup $update 2 -Seconds 120
        Check (!$controller.HasExited) 'The installer ended a controller that has work.'
        Check ((Get-Content -LiteralPath $report -Raw | ConvertFrom-Json).helperExit -eq 'application_environment_running') 'The installer did not name the running environment as its reason.'
        Write-File (Join-Path $stopState 'stop') ''
        Check ($controller.WaitForExit(10000)) 'The fixture controller did not stop.'
        # Nothing is ended without a person's answer, not even an orphan.
        $controller = Start-Controller '{"status":"prepared"}'
        Write-File (Join-Path $stopState 'linger') ''
        Run-Fixture $setup $update 2 -Seconds 120
        Check (!$controller.HasExited) 'The silent installer ended a remaining process.'
        Check ((Get-Content -LiteralPath $report -Raw | ConvertFrom-Json).helperExit -eq 'application_file_in_use') 'The installer did not report the remaining process.'
        Remove-Item -LiteralPath (Join-Path $stopState 'linger')
        Check ($controller.WaitForExit(10000)) 'The fixture controller did not stop.'
        # A read-only program file is not a running application.
        $locked = Join-Path $target 'resources/cage.exe'
        Set-ItemProperty -LiteralPath $locked -Name IsReadOnly -Value $true
        try { Run-Fixture $setup $update 2 -Seconds 120 } finally { Set-ItemProperty -LiteralPath $locked -Name IsReadOnly -Value $false }
        Check ((Get-Content -LiteralPath $report -Raw | ConvertFrom-Json).helperExit -eq 'application_file_unwritable') 'A read-only program file was reported as a running application.'
        Check (!(Test-Path -LiteralPath ($target + '.cage-installation.json'))) 'A refused update left a transaction receipt.'
        # The uninstaller below has to ask in the same way.
        $controller = Start-Controller '{"status":"prepared"}'
    } finally {
        if (Test-Path $key) {
            if ((Get-ItemProperty $key).InstallLocation -ne $target) { throw 'NSIS fixture registration changed owner; retained for inspection.' }
            Run-Fixture (Join-Path $target 'Uninstall.exe') @('/S',('/DIAGNOSTICS="' + $report + '.uninstall.json"'))
            # NSIS can return from its bootstrapper while the TEMP worker is
            # still running. Its helper removes the target before NSIS clears
            # registration and shortcuts, so target disappearance is not done.
            $deadline = [DateTime]::UtcNow.AddSeconds(120)
            while (((Test-Path -LiteralPath $target) -or (Test-Path $key) -or (Test-Path -LiteralPath $desktop) -or (Test-Path -LiteralPath $menu)) -and [DateTime]::UtcNow -lt $deadline) { Start-Sleep -Milliseconds 100 }
        }
        if ($controller -and !$controller.HasExited) { $controller.Kill(); $controller.WaitForExit() }
        foreach ($name in $savedStop.Keys) { [Environment]::SetEnvironmentVariable($name, $savedStop[$name]) }
    }
    $remaining = @{target = (Test-Path -LiteralPath $target); registration = (Test-Path $key); desktopShortcut = (Test-Path -LiteralPath $desktop); startMenu = (Test-Path -LiteralPath $menu)}
    if ($remaining.Values -contains $true) {
        foreach ($path in @("$report.uninstall.json", "$report.uninstall.json.helper.json")) {
            if ((Test-Path -LiteralPath $path) -and (Get-Item -LiteralPath $path).Length -le 8192) { Write-Output ('Quick NSIS uninstall diagnostic: ' + (Get-Content -LiteralPath $path -Raw)) }
        }
    }
    Check (!($remaining.Values -contains $true)) ('NSIS fixture did not finish uninstalling owned artifacts: ' + ($remaining | ConvertTo-Json -Compress))
    # A Codex Cage folder cleaned by hand keeps CageData but has lost its
    # identity file. The installer reuses it and keeps every remaining file.
    $leftover = Join-Path $scenario 'leftover target'
    Write-File (Join-Path $leftover 'CageData/vm/disk.vhdx') 'persistent disk'
    Write-File (Join-Path $leftover 'notes.txt') 'personal notes'
    # A failed reuse rolls back and finishes its receipt, so a rerun can start.
    $held = [IO.File]::Open((Join-Path $leftover 'notes.txt'), 'Open', 'Read', 'Read')
    try { Run-Fixture $setup @('/S','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$leftover") 2 } finally { $held.Dispose() }
    Check (!(Test-Path -LiteralPath ($leftover + '.cage-installation.json'))) 'A failed reuse left its receipt and blocks the next installation.'
    Check ((Get-Content (Join-Path $leftover 'notes.txt') -Raw) -eq 'personal notes') 'A failed reuse moved or lost a personal file.'
    Check ((Get-Content (Join-Path $leftover 'CageData/vm/disk.vhdx') -Raw) -eq 'persistent disk') 'A failed reuse changed CageData.'
    Check (!(Test-Path $key) -and !(Test-Path -LiteralPath (Join-Path $leftover 'program.txt'))) 'A failed reuse published or registered the program.'
    try {
        Run-Fixture $setup @('/S','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$leftover")
        Check ((Get-Content (Join-Path $leftover 'program.txt') -Raw) -eq 'fixture') 'NSIS refused a Codex Cage folder without its identity file.'
        Check ((Get-Content (Join-Path $leftover 'CageData/vm/disk.vhdx') -Raw) -eq 'persistent disk') 'Reusing a Codex Cage folder changed CageData.'
        Check ((Get-Content (Join-Path $leftover 'notes.txt') -Raw) -eq 'personal notes') 'Reusing a Codex Cage folder moved or lost a personal file.'
        Check ((Get-Content (Join-Path $leftover 'Cage.install-id') -Raw) -eq 'io.github.lee-xeo.claude-cage') 'The reused folder has no identity file.'
        Check (!(Test-Path -LiteralPath ($leftover + '.cage-installation.json'))) 'NSIS left the reuse receipt unfinished.'
        Check ((Get-ItemProperty $key).InstallLocation -eq $leftover) 'NSIS registered a different reused target.'
    } finally {
        if ((Test-Path $key) -and (Get-ItemProperty $key).InstallLocation -eq $leftover) {
            Run-Fixture (Join-Path $leftover 'Uninstall.exe') @('/S',('/DIAGNOSTICS="' + $report + '.uninstall.json"'))
            $deadline = [DateTime]::UtcNow.AddSeconds(120)
            while (((Test-Path -LiteralPath (Join-Path $leftover 'Uninstall.exe')) -or (Test-Path $key)) -and [DateTime]::UtcNow -lt $deadline) { Start-Sleep -Milliseconds 100 }
        }
    }
    Check (!(Test-Path $key) -and !(Test-Path -LiteralPath (Join-Path $leftover 'program.txt'))) 'Uninstalling the reused folder left the program or its registration.'
    Check ((Get-Content (Join-Path $leftover 'CageData/vm/disk.vhdx') -Raw) -eq 'persistent disk') 'Uninstalling the reused folder changed CageData.'
    # Another program's files still stop the installation before any change.
    $foreign = Join-Path $scenario 'foreign target'
    Write-File (Join-Path $foreign 'notes.txt') 'another program'
    Run-Fixture $setup @('/S','/DESKTOPSHORTCUT=0','/STARTMENUSHORTCUT=0',"/DIAGNOSTICS=`"$report`"","/D=$foreign") 2
    Check ((@(Get-ChildItem -LiteralPath $foreign -Force).Name -join ',') -eq 'notes.txt') 'NSIS changed a folder of another program.'
    Check (!(Test-Path $key)) 'NSIS registered a folder of another program.'
    Write-Output 'PASS: production NSIS silently installed/uninstalled its text-only fixture through PowerShell 5.1 transactions; no application or VM was started.'
}
try {
    if ($InstallerSmoke) { Test-InstallerTransaction }
    # A new install has no backup path or existing ownership manifest.
    $scenario = Join-Path $root 'first-install'
    $old = Join-Path $scenario 'empty-destination'; $stage = Join-Path $scenario 'staged'; $receipt = $old + '.cage-installation.json'
    [IO.Directory]::CreateDirectory($old) | Out-Null
    App $stage 'fresh'
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt)
    $transfer = Get-Content -LiteralPath $receipt -Raw | ConvertFrom-Json
    Check (!$transfer.backupPath -and @($transfer.moves).Count -eq 0) 'First install invented a backup or personal file transfer.'
    $recover = @('-Operation','recover-fresh','-Target',$old,'-Receipt',$receipt)
    # An older installer wrote neither proof field. Its intact stage can
    # still be left in place when the destination is empty.
    $transfer.PSObject.Properties.Remove('freshInstallId')
    $transfer.PSObject.Properties.Remove('freshManifestSha256')
    $transfer | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $receipt -Encoding UTF8
    Invoke-Helper $recover
    Check (!(Test-Path -LiteralPath $receipt) -and @(Get-ChildItem -LiteralPath $old -Force).Count -eq 0) 'Recovery blocked a retry or published an abandoned stage.'
    Check ((Get-Content -LiteralPath (Join-Path $stage 'program.txt') -Raw) -eq 'fresh') 'Recovery changed the abandoned stage.'
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt)
    Invoke-Helper @('-Operation','cancel-fresh','-Target',$old,'-Source',$old,'-Receipt',$receipt) 1
    Check (Test-Path -LiteralPath $receipt) 'A mismatched stage canceled an active transaction.'
    Write-File (Join-Path $old 'late.txt') 'personal data'
    Invoke-Helper $recover 1
    Check (Test-Path -LiteralPath $receipt) 'Automatic recovery cleared a transaction for a nonempty destination.'
    Invoke-Helper @('-Operation','cancel-fresh','-Target',$old,'-Source',$stage,'-Receipt',$receipt)
    Check (!(Test-Path -LiteralPath $receipt)) 'The unpublished first installation left a blocking receipt.'
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt) 1
    Check (!(Test-Path -LiteralPath $receipt) -and (Get-Content -LiteralPath (Join-Path $old 'late.txt') -Raw) -eq 'personal data') 'A changed destination was treated as an empty first installation.'
    Remove-Item -LiteralPath (Join-Path $old 'late.txt')
    # The interruption may also fall between removing the empty target and
    # renaming the stage. No update or incomplete record is safe to retire.
    [IO.Directory]::Delete($old)
    Prepare $old $stage $receipt
    Invoke-Helper $recover 1
    Check (Test-Path -LiteralPath $receipt) 'Automatic recovery retired an update with a backup path.'
    Remove-Item -LiteralPath $receipt
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt)
    $original = [IO.File]::ReadAllText($receipt)
    foreach ($field in @('backupPath','moves','files','directories')) {
        $partial = $original | ConvertFrom-Json
        $partial.PSObject.Properties.Remove($field)
        $partial | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $receipt -Encoding UTF8
        Invoke-Helper $recover 1
        Check (Test-Path -LiteralPath $receipt) "Automatic recovery accepted a record without $field."
    }
    [IO.File]::WriteAllText($receipt, $original, [Text.Encoding]::UTF8)
    [IO.Directory]::Move($stage, $stage + '-held')
    Invoke-Helper $recover 1
    Check ([IO.File]::ReadAllText($receipt) -ceq $original) 'Recovery changed the record after losing its stage.'
    Write-File (Join-Path $stage 'Cage.install-id') 'another program'
    Invoke-Helper $recover 1
    Check ([IO.File]::ReadAllText($receipt) -ceq $original) 'Recovery accepted a different staged application.'
    [IO.Directory]::Delete($stage, $true)
    [IO.Directory]::Move($stage + '-held', $stage)
    New-FileLink $old 'missing-target'
    Invoke-Helper $recover 1
    Check ([IO.File]::ReadAllText($receipt) -ceq $original) 'Recovery treated a dangling link as an absent destination.'
    [IO.File]::Delete($old)
    Invoke-Helper $recover
    Check (!(Test-Path -LiteralPath $old) -and !(Test-Path -LiteralPath $receipt)) 'Recovery failed with an absent destination.'
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt)
    [IO.Directory]::Move($stage, $old)
    Invoke-Helper @('-Operation','cancel-fresh','-Target',$old,'-Source',$stage,'-Receipt',$receipt) 1
    Check (Test-Path -LiteralPath $receipt) 'Cancellation removed the receipt of an already published installation.'
    $legacy = Get-Content -LiteralPath $receipt -Raw | ConvertFrom-Json
    $legacy.PSObject.Properties.Remove('freshInstallId')
    $legacy.PSObject.Properties.Remove('freshManifestSha256')
    $legacy | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $receipt -Encoding UTF8
    Invoke-Helper $recover 1
    Check (Test-Path -LiteralPath $receipt) 'Recovery guessed that a published directory came from an older receipt.'
    Invoke-Helper @('-Operation','complete','-Target',$old,'-Receipt',$receipt) -WithoutFileHash
    Check (!(Test-Path -LiteralPath $receipt)) 'First install did not finish its transaction.'

    # A crash after the atomic rename leaves no stage and no registration.
    # A retry may retire only the receipt for this particular publication.
    $published = Join-Path $scenario 'published'
    $pending = $published + '.cage-installation.json'
    $retry = @('-Operation','recover-fresh','-Target',$published,'-Receipt',$pending)
    App $stage 'fresh'
    Invoke-Helper @('-Operation','prepare','-Source',$published,'-Target',$stage,'-Receipt',$pending,'-KeepInPlace','CageData')
    [IO.Directory]::Move($stage, $published)
    $proof = [IO.File]::ReadAllText($pending)
    $manifest = Join-Path $published 'Cage.install-files.json'
    $manifestBytes = [IO.File]::ReadAllBytes($manifest)
    $sameBuild = Join-Path $old 'Cage.install-files.json'
    Check ((Get-Content -LiteralPath $manifest -Raw | ConvertFrom-Json).freshInstallId -cne
        (Get-Content -LiteralPath $sameBuild -Raw | ConvertFrom-Json).freshInstallId) 'Two first installs of the same build share a transaction ID.'
    foreach ($field in @('freshInstallId','freshManifestSha256')) {
        $partial = $proof | ConvertFrom-Json
        $partial.PSObject.Properties.Remove($field)
        $partial | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $pending -Encoding UTF8
        Invoke-Helper $retry 1
        Check (Test-Path -LiteralPath $pending) "Recovery accepted a published record without $field."
    }
    [IO.File]::WriteAllText($pending, $proof, [Text.Encoding]::UTF8)
    [IO.File]::Copy($sameBuild, $manifest, $true)
    Invoke-Helper $retry 1
    [IO.File]::WriteAllBytes($manifest, $manifestBytes)
    [IO.File]::AppendAllText($manifest, ' ')
    Invoke-Helper $retry 1
    [IO.File]::WriteAllBytes($manifest, $manifestBytes)
    New-FileLink $stage 'missing-stage'
    Invoke-Helper $retry 1
    [IO.File]::Delete($stage)
    foreach ($name in @('Cage.install-id','Uninstall.exe','Cage.install-files.json')) {
        $file = Join-Path $published $name
        [IO.File]::Move($file, $file + '.held')
        New-FileLink $file ($name + '.held')
        Invoke-Helper $retry 1
        [IO.File]::Delete($file)
        Write-File $file 'changed'
        Invoke-Helper $retry 1
        [IO.File]::Delete($file)
        [IO.File]::Move($file + '.held', $file)
    }
    Check ([IO.File]::ReadAllText($pending) -ceq $proof) 'An ambiguous publication changed the recovery record.'
    Write-File (Join-Path $published 'my-project/work.txt') 'personal data'
    Invoke-Helper $retry -WithoutFileHash
    Check (!(Test-Path -LiteralPath $pending) -and !(Test-Path -LiteralPath $stage)) 'The published installation still blocks a retry.'
    Check ([IO.File]::ReadAllText((Join-Path $published 'my-project/work.txt')) -ceq 'personal data' -and
        [IO.File]::ReadAllText((Join-Path $published 'program.txt')) -ceq 'fresh' -and
        (Get-FileHash -LiteralPath $manifest).Hash -eq ($proof | ConvertFrom-Json).freshManifestSha256) 'Recovery modified the published installation.'

    $diagnostic = Join-Path $scenario 'diagnostic.json'
    Write-File (Join-Path $old 'Cage.install-files.json') 'invalid-private-manifest'
    Invoke-Helper @('-Operation','prepare','-Target',$old,'-Receipt',$receipt,'-Diagnostics',$diagnostic) 1
    $text = Get-Content -LiteralPath $diagnostic -Raw
    $failure = $text | ConvertFrom-Json
    Check ($failure.operation -eq 'prepare' -and $failure.phase -eq 'reading_new_manifest' -and @($failure.errors).Count -gt 0) 'Helper omitted its safe failure classification.'
    Check (!$text.Contains($root) -and !$text.Contains('invalid-private-manifest') -and !$text.Contains('message')) 'Helper diagnostic contains file paths or private error text.'

    foreach ($manifestState in @('current','missing','invalid')) {
        $scenario = Join-Path $root $manifestState
        $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
        App $old 'old'; App $stage 'new'
        $manifest = Join-Path $old 'Cage.install-files.json'
        if ($manifestState -eq 'missing') { Remove-Item $manifest }
        if ($manifestState -eq 'invalid') { Write-File $manifest '{broken' }
        Write-File (Join-Path $old 'my-project/work.txt') 'project data'
        Write-File (Join-Path $old 'resources/customizable.txt') 'user customization'
        Write-File (Join-Path $scenario 'outside/config.txt') 'outside data'
        [IO.Directory]::CreateDirectory((Join-Path $old 'empty-project')) | Out-Null
        foreach ($file in @('state/guest-media/system.img','state/lima/instance/disk','cache/lima/image')) {
            Write-File (Join-Path $old ('CageData/' + $file)) ('persistent-' + $file)
        }
        Prepare $old $stage $receipt
        Check ((Get-Content (Join-Path $old 'program.txt') -Raw) -eq 'old') 'Preparation modified the original installation.'
        $backup = Commit $old $stage $receipt
        Check ((Get-Content (Join-Path $old 'program.txt') -Raw) -eq 'new') 'New program was overwritten by legacy files.'
        Check ((Get-Content (Join-Path $old 'my-project/work.txt') -Raw) -eq 'project data') 'Project data was lost.'
        Check ((Get-Content (Join-Path $scenario 'outside/config.txt') -Raw) -eq 'outside data') 'External profile was modified.'
        Check (Test-Path (Join-Path $old 'empty-project') -PathType Container) 'Empty project directory was lost.'
        $copies = @(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -File -Recurse | Where-Object { (Get-Content $_.FullName -Raw) -eq 'user customization' })
        Check ($copies.Count -eq 1) 'Modified same-name program content was not retained exactly once.'
        Check (!(Test-Path $backup)) 'Completed transfer left a full old application copy.'
        foreach ($file in @('state/guest-media/system.img','state/lima/instance/disk','cache/lima/image')) {
            Check ((Get-Content (Join-Path $old ('CageData/' + $file)) -Raw) -eq ('persistent-' + $file)) 'Update changed CageData.'
        }
        $embedded = Join-Path $scenario 'embedded.json'
        Copy-Item (Join-Path $old 'Cage.install-files.json') $embedded
        Write-File (Join-Path $old 'resources/customizable.txt') 'new customization'
        Invoke-Helper @('-Operation','uninstall','-Target',$old,'-Manifest',$embedded)
        Check (!(Test-Path (Join-Path $old 'program.txt'))) 'Uninstaller retained an unchanged program file.'
        Check ((Get-Content (Join-Path $old 'my-project/work.txt') -Raw) -eq 'project data') 'Uninstall deleted a project.'
        Check ((Get-Content (Join-Path $old 'resources/customizable.txt') -Raw) -eq 'new customization') 'Uninstall deleted a modified program file.'
        Check (Test-Path (Join-Path $old 'empty-project') -PathType Container) 'Uninstall deleted an unknown empty project.'
        Check (Test-Path (Join-Path $old 'Cage.install-id')) 'Retained data directory cannot be recognized on reinstall.'
        foreach ($file in @('state/guest-media/system.img','state/lima/instance/disk','cache/lima/image')) {
            Check ((Get-Content (Join-Path $old ('CageData/' + $file)) -Raw) -eq ('persistent-' + $file)) 'Uninstall changed CageData.'
        }
        App $stage 'reinstalled'
        # This name sorts before Cage-preserved-files. Its preservation can
        # create the destination of the prior archive before that archive moves.
        Write-File (Join-Path $old 'A.dll') 'leftover library'
        Prepare $old $stage $receipt
        $null = Commit $old $stage $receipt
        Check ((Get-Content (Join-Path $old 'my-project/work.txt') -Raw) -eq 'project data') 'Reinstall after uninstall lost the project.'
        $retained = @(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -File -Recurse)
        foreach ($value in @('user customization', 'new customization', 'leftover library')) {
            Check (@($retained | Where-Object { (Get-Content $_.FullName -Raw) -eq $value }).Count -eq 1) "Reinstall lost or duplicated $value."
        }
        foreach ($file in @('state/guest-media/system.img','state/lima/instance/disk','cache/lima/image')) {
            Check ((Get-Content (Join-Path $old ('CageData/' + $file)) -Raw) -eq ('persistent-' + $file)) 'Reinstall changed CageData.'
        }
    }
    $scenario = Join-Path $root 'concurrent'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $old 'old'; App $stage 'new'
    Write-File (Join-Path $old 'project.txt') 'first'
    Prepare $old $stage $receipt
    Write-File (Join-Path $old 'project.txt') 'late edit'
    Write-File (Join-Path $old 'new-project.txt') 'created during install'
    [IO.Directory]::CreateDirectory((Join-Path $old 'late-empty-project')) | Out-Null
    $null = Commit $old $stage $receipt
    $late = @(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -File -Recurse)
    Check ((Get-Content (Join-Path $old 'project.txt') -Raw) -eq 'late edit') 'Concurrent edit was deleted.'
    Check (@($late | Where-Object { (Get-Content $_.FullName -Raw) -eq 'created during install' }).Count -eq 1) 'Concurrent new file was deleted.'
    Check (@(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -Directory -Recurse | Where-Object Name -eq 'late-empty-project').Count -eq 1) 'Concurrent empty project was deleted.'
    $scenario = Join-Path $root 'rollback'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $old 'old'; App $stage 'new'
    Write-File (Join-Path $old 'project.txt') 'rollback project'
    Write-File (Join-Path $old 'CageData/state/lima/disk') 'rollback disk'
    Prepare $old $stage $receipt
    Invoke-Helper @('-Operation','cancel-fresh','-Target',$old,'-Source',$stage,'-Receipt',$receipt) 1
    Check (Test-Path -LiteralPath $receipt) 'First-install cancellation removed an update receipt.'
    $backup = $old + '-backup'
    [IO.Directory]::Move($old, $backup)
    Remove-Item -LiteralPath $stage -Recurse
    try { [IO.Directory]::Move($stage, $old); throw 'Expected the missing stage to fail.' }
    catch [IO.DirectoryNotFoundException] { [IO.Directory]::Move($backup, $old) }
    Invoke-Helper @('-Operation','complete','-Target',$old,'-Receipt',$receipt)
    Check ((Get-Content (Join-Path $old 'project.txt') -Raw) -eq 'rollback project') 'Failed replacement lost the original project.'
    Check ((Get-Content (Join-Path $old 'program.txt') -Raw) -eq 'old') 'Failed replacement changed the original program.'
    Check ((Get-Content (Join-Path $old 'CageData/state/lima/disk') -Raw) -eq 'rollback disk') 'Failed replacement changed CageData.'
    $stage = Join-Path $scenario 'staged-again'; App $stage 'new'
    $locked = [IO.File]::Open((Join-Path $old 'program.txt'), 'Open', 'ReadWrite', 'None')
    try { Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',$backup) 1 }
    finally { $locked.Dispose() }
    Check ((Get-Content (Join-Path $old 'project.txt') -Raw) -eq 'rollback project') 'Failed preparation changed a locked project.'
    $fresh = Join-Path $root 'fresh'; App $fresh 'fresh'
    $embedded = Join-Path $root 'fresh-embedded.json'; Copy-Item (Join-Path $fresh 'Cage.install-files.json') $embedded
    Invoke-Helper @('-Operation','uninstall','-Target',$fresh,'-Manifest',$embedded)
    Check (!(Test-Path $fresh)) 'An unmodified installation was not fully removed.'
    if ($windows) {
        # NSIS embeds the build manifest before writing Uninstall.exe. Only
        # the installed manifest has the hash that lets a retry remove it.
        $retryFiles = @('Cage.install-files.json', 'Uninstall.exe', 'Cage.install-id')
        foreach ($blocked in $retryFiles) {
            $scenario = Join-Path $root ('uninstall-retry-' + $blocked)
            $old = Join-Path $scenario 'installed'; App $old 'retry'
            $embedded = Join-Path $scenario 'embedded.json'
            $payload = Get-Content -LiteralPath (Join-Path $old 'Cage.install-files.json') -Raw | ConvertFrom-Json
            $payload.files = @($payload.files | Where-Object path -ne 'Uninstall.exe')
            $payload | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $embedded -Encoding UTF8
            $uninstall = @('-Operation','uninstall','-Target',$old,'-Manifest',$embedded)
            $held = [IO.File]::Open((Join-Path $old $blocked), 'Open', 'Read', 'Read')
            try { Invoke-Helper $uninstall 1 } finally { $held.Dispose() }
            foreach ($name in $retryFiles) {
                Check (Test-Path -LiteralPath (Join-Path $old $name) -PathType Leaf) "Locking $blocked lost $name before retry."
            }
            Invoke-Helper $uninstall
            Check (!(Test-Path -LiteralPath $old)) "Uninstall did not finish after releasing $blocked."
        }
        # Only the empty root may remain locked after the launcher is gone.
        # The NSIS worker must still be able to remove the app registration.
        $scenario = Join-Path $root 'uninstall-held-root'
        $old = Join-Path $scenario 'installed'; App $old 'held-root'
        $embedded = Join-Path $scenario 'embedded.json'
        Copy-Item -LiteralPath (Join-Path $old 'Cage.install-files.json') -Destination $embedded
        $cwd = [IO.Directory]::GetCurrentDirectory()
        try {
            [IO.Directory]::SetCurrentDirectory($old)
            Invoke-Helper @('-Operation','uninstall','-Target',$old,'-Manifest',$embedded)
            Check (@(Get-ChildItem -LiteralPath $old -Force).Count -eq 0) 'Uninstall left files in the held installation directory.'
        } finally { [IO.Directory]::SetCurrentDirectory($cwd) }
        [IO.Directory]::Delete($old)
    }
    $scenario = Join-Path $root 'links'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $old 'old'; App $stage 'new'
    Write-File (Join-Path $scenario 'outside/target.txt') 'external link target'
    [IO.Directory]::CreateDirectory((Join-Path $old 'my-project')) | Out-Null
    New-FileLink (Join-Path $old 'my-project/relative.txt') '../../outside/target.txt'
    New-FileLink (Join-Path $old 'my-project/missing.txt') 'missing-target'
    $junction = Join-Path $old 'my-project/junction'
    if ($windows) {
        & cmd.exe /c mklink /J $junction (Join-Path $scenario 'outside') | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated junction fixture.' }
    } else { [IO.Directory]::CreateSymbolicLink($junction, (Join-Path $scenario 'outside')) | Out-Null }
    Prepare $old $stage $receipt
    $null = Commit $old $stage $receipt
    Check ((Read-Link (Join-Path $old 'my-project/relative.txt')) -eq '../../outside/target.txt') 'Relative symlink text changed during installation.'
    Check ((Get-Content (Join-Path $old 'my-project/relative.txt') -Raw) -eq 'external link target') 'Relative symlink no longer reaches its target.'
    Check ((Read-Link (Join-Path $old 'my-project/missing.txt')) -eq 'missing-target') 'Dangling symlink was lost.'
    Check ((Get-Content (Join-Path $junction 'target.txt') -Raw) -eq 'external link target') 'Directory link was not retained.'
    $embedded = Join-Path $scenario 'embedded.json'; Copy-Item (Join-Path $old 'Cage.install-files.json') $embedded
    Invoke-Helper @('-Operation','uninstall','-Target',$old,'-Manifest',$embedded)
    Check ((Get-Content (Join-Path $scenario 'outside/target.txt') -Raw) -eq 'external link target') 'Uninstall changed an external link target.'
    Check ((Read-Link (Join-Path $old 'my-project/relative.txt')) -eq '../../outside/target.txt') 'Uninstall removed a project link.'
    $scenario = Join-Path $root 'linked-program-directory'
    $old = Join-Path $scenario 'installed'; App $old 'old'
    $embedded = Join-Path $scenario 'embedded.json'; Copy-Item (Join-Path $old 'Cage.install-files.json') $embedded
    Write-File (Join-Path $scenario 'outside/customizable.txt') 'default-old'
    Remove-Item (Join-Path $old 'resources') -Recurse
    if ($windows) {
        & cmd.exe /c mklink /J (Join-Path $old 'resources') (Join-Path $scenario 'outside') | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated junction fixture.' }
    } else { [IO.Directory]::CreateSymbolicLink((Join-Path $old 'resources'), (Join-Path $scenario 'outside')) | Out-Null }
    Invoke-Helper @('-Operation','uninstall','-Target',$old,'-Manifest',$embedded)
    Check ((Get-Content (Join-Path $scenario 'outside/customizable.txt') -Raw) -eq 'default-old') 'Uninstall followed a replaced program directory link.'
    Check ([bool]((Get-Item (Join-Path $old 'resources') -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)) 'Uninstall removed a user directory link.'
    $scenario = Join-Path $root 'linked-installation-root'
    $actual = Join-Path $scenario 'actual'; $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $actual 'old'; App $stage 'new'
    Write-File (Join-Path $actual 'my-project/work.txt') 'external installation project'
    if ($windows) {
        & cmd.exe /c mklink /J $old $actual | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated installation junction.' }
    } else { [IO.Directory]::CreateSymbolicLink($old, $actual) | Out-Null }
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt) 1
    Check ((Get-Content (Join-Path $actual 'my-project/work.txt') -Raw) -eq 'external installation project') 'Preparation followed the installation root link and changed its target.'
    Check (!(Test-Path $receipt)) 'Preparation published a transaction for a redirected installation root.'
    $scenario = Join-Path $root 'move-rollback'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $old 'old'; App $stage 'new'
    Write-File (Join-Path $old 'first-project/work.txt') 'first user project'
    Write-File (Join-Path $old 'second-project/work.txt') 'second user project'
    New-FileLink (Join-Path $old 'first-project/link.txt') 'work.txt'
    Prepare $old $stage $receipt
    $moves = @((Get-Content $receipt -Raw | ConvertFrom-Json).moves)
    $backup = $old + '-backup'; [IO.Directory]::Move($old, $backup)
    [IO.Directory]::CreateDirectory((Join-Path $stage $moves[-1].destination)) | Out-Null
    Invoke-Helper @('-Operation','move','-Source',$backup,'-Target',$stage,'-Receipt',$receipt) 1
    Invoke-Helper @('-Operation','restore','-Source',$stage,'-Target',$backup,'-Receipt',$receipt)
    [IO.Directory]::Move($backup, $old)
    Check ((Get-Content (Join-Path $old 'first-project/work.txt') -Raw) -eq 'first user project') 'Rollback missed an already moved project.'
    Check ((Get-Content (Join-Path $old 'second-project/work.txt') -Raw) -eq 'second user project') 'Rollback changed the project whose move failed.'
    Check ((Read-Link (Join-Path $old 'first-project/link.txt')) -eq 'work.txt') 'Rollback changed a relative project link.'
    $scenario = Join-Path $root 'type-conflicts'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    App $old 'old'; App $stage 'new'
    Remove-Item (Join-Path $old 'Cage.install-files.json')
    Write-File (Join-Path $old 'obsolete.dll') 'obsolete library'
    Write-File (Join-Path $old 'resources/new-tool/data.txt') 'user directory'
    Write-File (Join-Path $stage 'resources/new-tool') 'new program file'
    Prepare $old $stage $receipt
    $null = Commit $old $stage $receipt
    Check (!(Test-Path (Join-Path $old 'obsolete.dll'))) 'Legacy unknown DLL remained in the new application loader path.'
    Check ((Get-Content (Join-Path $old 'resources/new-tool') -Raw) -eq 'new program file') 'A user directory replaced a new program file.'
    $retained = @(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -File -Recurse)
    Check (@($retained | Where-Object { (Get-Content $_.FullName -Raw) -eq 'obsolete library' }).Count -eq 1) 'Legacy DLL bytes were lost.'
    Check (@($retained | Where-Object { (Get-Content $_.FullName -Raw) -eq 'user directory' }).Count -eq 1) 'Conflicting user directory was lost.'
    # Packaged Windows installations keep their default storage in CageData.
    # A registered VM may hold its disk open; the update must neither move
    # nor wait for it, and the installation folder itself stays (#108).
    $scenario = Join-Path $root 'kept-data'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
    $backup = $old + '-backup'
    App $old 'old'; App $stage 'new'
    Write-File (Join-Path $old 'CageData/vm/disk.vhdx') 'persistent disk'
    Write-File (Join-Path $old 'my-project/work.txt') 'kept project'
    $disk = [IO.File]::Open((Join-Path $old 'CageData/vm/disk.vhdx'), 'Open', 'Read', 'Read')
    try {
        Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',$backup,'-KeepInPlace','CageData')
        Check (!(@((Get-Content $receipt -Raw | ConvertFrom-Json).moves) | Where-Object { $_.path -like 'CageData*' })) 'Preparation scheduled the kept data folder for a move.'
        Invoke-Helper @('-Operation','detach','-Source',$old,'-Target',$backup,'-Receipt',$receipt)
        Check ((@(Get-ChildItem -LiteralPath $old -Force).Name -join ',') -eq 'CageData') 'Detaching left program entries or moved the kept data folder.'
        Invoke-Helper @('-Operation','move','-Source',$backup,'-Target',$stage,'-Receipt',$receipt)
        Invoke-Helper @('-Operation','attach','-Source',$stage,'-Target',$old,'-Receipt',$receipt)
        Check (!(Test-Path -LiteralPath $stage)) 'Attaching left the staged folder behind.'
        Invoke-Helper @('-Operation','cleanup','-Source',$backup,'-Target',$old,'-Receipt',$receipt)
    } finally { $disk.Dispose() }
    Check ((Get-Content (Join-Path $old 'program.txt') -Raw) -eq 'new') 'The kept-data update did not publish the new program.'
    Check ((Get-Content (Join-Path $old 'CageData/vm/disk.vhdx') -Raw) -eq 'persistent disk') 'The kept data changed.'
    Check ((Get-Content (Join-Path $old 'my-project/work.txt') -Raw) -eq 'kept project') 'The kept-data update lost a project.'
    Check (!(Test-Path -LiteralPath $backup) -and !(Test-Path -LiteralPath $receipt)) 'The kept-data update left its backup or receipt.'
    if ($windows) {
        # An open program file blocks detaching; every moved entry returns and
        # the diagnostic names only the kind of entry, never its path.
        $scenario = Join-Path $root 'detach-rollback'
        $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'staged'; $receipt = Join-Path $scenario 'receipt.json'
        $backup = $old + '-backup'; $diagnostic = Join-Path $scenario 'detach.json'
        App $old 'old'; App $stage 'new'
        Write-File (Join-Path $old 'CageData/vm/disk.vhdx') 'persistent disk'
        Write-File (Join-Path $old 'my-project/work.txt') 'kept project'
        $before = @(Get-ChildItem -LiteralPath $old -Force).Name -join ','
        Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',$backup,'-KeepInPlace','CageData')
        $held = [IO.File]::Open((Join-Path $old 'program.txt'), 'Open', 'Read', 'Read')
        try { Invoke-Helper @('-Operation','detach','-Source',$old,'-Target',$backup,'-Receipt',$receipt,'-Diagnostics',$diagnostic) 1 }
        finally { $held.Dispose() }
        Check ((@(Get-ChildItem -LiteralPath $old -Force).Name -join ',') -eq $before) 'A failed detach did not return every moved entry.'
        Check (!(Test-Path -LiteralPath $backup)) 'A failed detach left an empty backup folder.'
        $text = Get-Content -LiteralPath $diagnostic -Raw
        $failure = $text | ConvertFrom-Json
        Check ($failure.operation -eq 'detach' -and $failure.blocked -eq 'program') 'The detach diagnostic did not classify the blocking entry.'
        Check (!$text.Contains($root) -and !$text.Contains('program.txt')) 'The detach diagnostic contains file paths.'
        # Completion may validate all entries but still fail to retire the
        # receipt. Its contents and the staged application must remain usable.
        $originalReceipt = [IO.File]::ReadAllText($receipt)
        $held = [IO.File]::Open($receipt, 'Open', 'Read', 'Read')
        try { Invoke-Helper @('-Operation','complete','-Target',$old,'-Receipt',$receipt) 1 }
        finally { $held.Dispose() }
        Check ([IO.File]::ReadAllText($receipt) -ceq $originalReceipt) 'Failed completion changed the recovery record.'
        Check ([IO.File]::ReadAllText((Join-Path $stage 'program.txt')) -eq 'new') 'Failed completion discarded the stage.'
        Invoke-Helper @('-Operation','complete','-Target',$old,'-Receipt',$receipt)
        Check (!(Test-Path -LiteralPath $receipt)) 'Completing a failed detach left its receipt.'

        # Windows lets the installer move each child but not remove a stage
        # held as another process's current directory. Exercise the same
        # recovery sequence as NSIS, then retry with the original data.
        Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',$backup,'-KeepInPlace','CageData')
        Invoke-Helper @('-Operation','detach','-Source',$old,'-Target',$backup,'-Receipt',$receipt)
        Invoke-Helper @('-Operation','move','-Source',$backup,'-Target',$stage,'-Receipt',$receipt)
        $cwd = [IO.Directory]::GetCurrentDirectory()
        try {
            [IO.Directory]::SetCurrentDirectory($stage)
            Invoke-Helper @('-Operation','attach','-Source',$stage,'-Target',$old) 1
        } finally { [IO.Directory]::SetCurrentDirectory($cwd) }
        Check ((@(Get-ChildItem -LiteralPath $old -Force).Name -join ',') -eq 'CageData') 'An unsuccessful attach published staged entries.'
        Check ((Get-Content -LiteralPath (Join-Path $stage 'my-project/work.txt') -Raw) -eq 'kept project') 'A failed attach left the project outside the recovery stage.'
        Invoke-Helper @('-Operation','restore','-Source',$stage,'-Target',$backup,'-Receipt',$receipt)
        Invoke-Helper @('-Operation','attach','-Source',$backup,'-Target',$old)
        Invoke-Helper @('-Operation','complete','-Target',$old,'-Receipt',$receipt)
        Check (!(Test-Path -LiteralPath $receipt)) 'Restoring a failed attach left a blocking receipt.'
        Check ((Get-Content -LiteralPath (Join-Path $old 'program.txt') -Raw) -eq 'old') 'Restoring a failed attach lost the original program.'
        Check ((Get-Content -LiteralPath (Join-Path $old 'my-project/work.txt') -Raw) -eq 'kept project') 'Restoring a failed attach lost the project.'
        Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',$backup,'-KeepInPlace','CageData')
        Invoke-Helper @('-Operation','detach','-Source',$old,'-Target',$backup,'-Receipt',$receipt)
        Invoke-Helper @('-Operation','move','-Source',$backup,'-Target',$stage,'-Receipt',$receipt)
        Invoke-Helper @('-Operation','attach','-Source',$stage,'-Target',$old)
        Invoke-Helper @('-Operation','cleanup','-Source',$backup,'-Target',$old,'-Receipt',$receipt)
        Check ((Get-Content -LiteralPath (Join-Path $old 'program.txt') -Raw) -eq 'new') 'The retry did not publish the new program.'
        Check ((Get-Content -LiteralPath (Join-Path $old 'CageData/vm/disk.vhdx') -Raw) -eq 'persistent disk') 'The retry changed the original virtual disk.'
        Check ((Get-Content -LiteralPath (Join-Path $old 'my-project/work.txt') -Raw) -eq 'kept project') 'The retry lost the project.'
        Check (!(Test-Path -LiteralPath $receipt)) 'The retry left a blocking receipt.'
    }
    $scenario = Join-Path $root 'legacy-automatic-rollback'
    $old = Join-Path $scenario 'installed'; $stage = Join-Path $scenario 'restored'; $receipt = Join-Path $scenario 'receipt.json'
    App $stage 'old-program'
    Remove-Item (Join-Path $stage 'Cage.install-files.json')
    Write-File (Join-Path $stage 'my-project/work.txt') 'before attempted update'
    Write-File (Join-Path $stage 'personal.txt') 'old personal file'
    App $old 'failed-new-program'
    Write-File (Join-Path $old 'my-project/work.txt') 'saved while the new version was running'
    Write-File (Join-Path $old 'personal.txt') 'latest personal file'
    New-FileLink (Join-Path $old 'my-project/latest-link.txt') 'work.txt'
    Invoke-Helper @('-Operation','prepare','-Source',$old,'-Target',$stage,'-Receipt',$receipt,'-Backup',($old+'-backup'),'-LegacyTarget')
    $null = Commit $old $stage $receipt
    Check ((Get-Content (Join-Path $old 'program.txt') -Raw) -eq 'old-program') 'Legacy recovery did not restore the previous program.'
    Check ((Get-Content (Join-Path $old 'my-project/work.txt') -Raw) -eq 'saved while the new version was running') 'Legacy recovery put an old project at the active path.'
    Check ((Get-Content (Join-Path $old 'personal.txt') -Raw) -eq 'latest personal file') 'Legacy recovery put an old personal file at the active path.'
    Check ((Read-Link (Join-Path $old 'my-project/latest-link.txt')) -eq 'work.txt') 'Legacy recovery lost the current relative link.'
    $previousCopies = @(Get-ChildItem (Join-Path $old 'Cage-preserved-files') -File -Recurse)
    Check (@($previousCopies | Where-Object { (Get-Content $_.FullName -Raw) -eq 'before attempted update' }).Count -eq 1) 'Legacy recovery deleted the previous project version.'
    Check (@($previousCopies | Where-Object { (Get-Content $_.FullName -Raw) -eq 'old personal file' }).Count -eq 1) 'Legacy recovery deleted the previous personal-file version.'
    # A second attempt starts with the first rollback's partial manifest.
    # CopyTree excludes the archive, which stays with the live installation.
    $retry = Join-Path $scenario 'second-attempt'
    App $retry 'second-failed-program'
    [IO.Directory]::Move((Join-Path $old 'Cage-preserved-files'), (Join-Path $retry 'Cage-preserved-files'))
    Write-File (Join-Path $retry 'my-project/work.txt') 'saved on the second attempt'
    Write-File (Join-Path $retry 'personal.txt') 'second personal edit'
    Invoke-Helper @('-Operation','prepare','-Source',$retry,'-Target',$old,'-Receipt',$receipt,'-Backup',($retry+'-backup'),'-LegacyTarget')
    $null = Commit $retry $old $receipt
    Check ((Get-Content (Join-Path $retry 'program.txt') -Raw) -eq 'old-program') 'Repeated recovery lost the original application.'
    Check ((Get-Content (Join-Path $retry 'my-project/work.txt') -Raw) -eq 'saved on the second attempt') 'Repeated recovery reverted a project edit.'
    Check ((Get-Content (Join-Path $retry 'personal.txt') -Raw) -eq 'second personal edit') 'Repeated recovery reverted a personal file.'
    $previousCopies = @(Get-ChildItem (Join-Path $retry 'Cage-preserved-files') -File -Recurse | Where-Object Name -eq 'work.txt')
    Check (@($previousCopies | Where-Object { (Get-Content $_.FullName -Raw) -eq 'before attempted update' }).Count -eq 1) 'Repeated recovery lost or duplicated the earliest project version.'
    Check (@($previousCopies | Where-Object { (Get-Content $_.FullName -Raw) -eq 'saved while the new version was running' }).Count -eq 1) 'Repeated recovery lost the first edit.'
    if ($windows) {
        & $HelperShell -NoProfile -File (Join-Path $PSScriptRoot 'test-windows-verified-file-deletion.ps1')
        if ($LASTEXITCODE -ne 0) { throw 'Verified-handle deletion regression failed.' }
    }
    Write-Output "Installation file ownership: $checks checks passed."
} finally {
    if (Test-Path -LiteralPath $root) { Remove-TestTree $root; [IO.Directory]::Delete($root) }
}
