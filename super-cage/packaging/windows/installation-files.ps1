#requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('prepare', 'move', 'restore', 'cleanup', 'complete', 'cancel-fresh', 'recover-fresh', 'uninstall', 'detach', 'attach')][string]$Operation,
    [Parameter(Mandatory)][string]$Target,
    [string]$Source,
    [string]$Receipt,
    [string]$Manifest,
    [string]$Backup,
    [string]$Diagnostics,
    [switch]$LegacyTarget,
    # Top-level folders that stay in the installation folder during an update.
    # A VM registered on a disk inside CageData keeps its path and handles.
    [string[]]$KeepInPlace = @()
)
$ErrorActionPreference = 'Stop'
$diagnosticStep = 'initializing'
# Which kind of entry blocked a move: never its name, path or message.
$blockedEntry = $null
trap {
    $failure = $_
    if ($Diagnostics) {
        try {
          if (!(Test-Path -LiteralPath $Diagnostics)) {
            $chain = @()
            $exception = $failure.Exception
            for ($index = 0; $exception -and $index -lt 4; $index++) {
                $chain += @{type = $exception.GetType().FullName; hresult = $exception.HResult}
                $exception = $exception.InnerException
            }
            $lines = @([regex]::Matches($failure.ScriptStackTrace, ': line (\d+)') | ForEach-Object { [int]$_.Groups[1].Value })
            @{operation = $Operation; phase = $diagnosticStep; pointerSize = [IntPtr]::Size; errors = $chain; lines = $lines; category = [string]$failure.CategoryInfo.Category; blocked = $blockedEntry} | ConvertTo-Json -Depth 4 |
                Set-Content -LiteralPath $Diagnostics -Encoding UTF8
          }
        } catch { }
    }
    throw $failure
}
$manifestName = 'Cage.install-files.json'
$identityName = 'Cage.install-id'

function Read-FileManifest([string]$Path, [ref]$FileHash, [string]$ExpectedFreshInstallId) {
    $files = [Collections.Generic.Dictionary[string,string]]::new([StringComparer]::OrdinalIgnoreCase)
    if (!(Test-Path -LiteralPath $Path -PathType Leaf)) { return ,$files }
    if ((Get-Item -LiteralPath $Path -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) { return ,$files }
    if ($null -ne $FileHash) {
        # Hash and parse the same bytes for uninstall and first-install recovery.
        $stream = Open-ReadLocked $Path
        try {
            $FileHash.Value = Stream-Hash $stream
            $reader = [IO.StreamReader]::new($stream, [Text.Encoding]::UTF8)
            try { $text = $reader.ReadToEnd() } finally { $reader.Dispose() }
        } finally { $stream.Dispose() }
    }
    try {
        if ($null -eq $FileHash) { $text = Get-Content -LiteralPath $Path -Raw -Encoding UTF8 }
        $value = $text | ConvertFrom-Json
        if ($value.version -ne 1) { throw 'Unknown installation manifest version.' }
        if ($ExpectedFreshInstallId -and ($value.freshInstallId -isnot [string] -or $value.freshInstallId -cne $ExpectedFreshInstallId)) {
            throw 'The manifest belongs to another installation.'
        }
        foreach ($entry in $value.files) {
            if (!$entry.path -or $entry.path -match '(^/|[\\:]|(^|/)\.\.?(/|$))' -or $entry.sha256 -notmatch '^[a-fA-F0-9]{64}$' -or $files.ContainsKey($entry.path)) {
                throw 'Invalid installation manifest entry.'
            }
            $files.Add($entry.path, $entry.sha256.ToLowerInvariant())
        }
    } catch {
        # An unreadable legacy manifest grants no permission to delete files.
        $files.Clear()
    }
    return ,$files
}

function Directory-Paths([string[]]$Paths) {
    $directories = [Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    $null = $directories.Add('')
    foreach ($path in $Paths) {
        $parent = Split-Path $path -Parent
        while ($parent) { $null = $directories.Add($parent.Replace('\', '/')); $parent = Split-Path $parent -Parent }
    }
    return ,$directories
}

function Read-Tree([string]$Root, [string[]]$KnownPaths) {
    $entries = [Collections.Generic.List[object]]::new()
    $directories = [Collections.Generic.Queue[string]]::new()
    $neededDirectories = Directory-Paths $KnownPaths
    foreach ($path in $KnownPaths) { $null = $neededDirectories.Add($path) }
    $directories.Enqueue($Root)
    while ($directories.Count) {
        foreach ($entry in Get-ChildItem -LiteralPath $directories.Dequeue() -Force) {
            $entries.Add($entry)
            if ($entry.PSIsContainer -and !($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                if ($null -eq $KnownPaths -or $neededDirectories.Contains((Relative-Path $Root $entry.FullName))) { $directories.Enqueue($entry.FullName) }
            }
        }
    }
    return $entries.ToArray()
}

function Relative-Path([string]$Root, [string]$Path) {
    return $Path.Substring($Root.TrimEnd([IO.Path]::DirectorySeparatorChar).Length + 1).Replace('\', '/')
}

function Open-ReadLocked([string]$Path) {
    return [IO.File]::Open($Path, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read -bor [IO.FileShare]::Delete)
}

function Stream-Hash([IO.Stream]$Stream) {
    $algorithm = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($algorithm.ComputeHash($Stream))).Replace('-', '').ToLowerInvariant() }
    finally { $algorithm.Dispose(); $Stream.Position = 0 }
}

function Initialize-VerifiedDeletion {
    if (!('CageVerifiedFile' -as [type])) { Add-Type -Path (Join-Path $PSScriptRoot 'verified-file-deletion.cs') }
}

function Remove-MatchingFile([string]$Root, [string]$Relative, [string]$Hash) {
    $Path = Join-Path $Root $Relative
    if (!(Test-Path -LiteralPath $Path -PathType Leaf)) { return }
    if ((Get-Item -LiteralPath $Path -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) { return }
    $windows = $env:OS -eq 'Windows_NT'
    if ($windows) { Initialize-VerifiedDeletion; $stream = [CageVerifiedFile]::Open($Root, $Relative) }
    else { $stream = Open-ReadLocked $Path }
    try {
        if ((Stream-Hash $stream) -eq $Hash) {
            if ($windows) { [CageVerifiedFile]::Delete($stream) } else { [IO.File]::Delete($Path) }
        }
    }
    finally { $stream.Dispose() }
}

function Remove-EmptyDirectories([string]$Root, [string[]]$KnownDirectories) {
    foreach ($directory in @(Read-Tree $Root $KnownDirectories | Where-Object { $_.PSIsContainer -and !($_.Attributes -band [IO.FileAttributes]::ReparsePoint) } | Sort-Object { $_.FullName.Length } -Descending)) {
        if ((Relative-Path $Root $directory.FullName) -in $KnownDirectories -and @(Get-ChildItem -LiteralPath $directory.FullName -Force).Count -eq 0) {
            [IO.Directory]::Delete($directory.FullName)
        }
    }
}

function Preserved-Destination([string]$Relative, [bool]$Quarantine) {
    $path = Join-Path $Target $Relative
    $parent = Split-Path $path -Parent
    $conflict = $Quarantine -or (Test-Path -LiteralPath $path)
    while ($parent -ne $Target) {
        if (Test-Path -LiteralPath $parent -PathType Leaf) { $conflict = $true; break }
        $parent = Split-Path $parent -Parent
    }
    if ($conflict) { return $recovery + '/' + $Relative }
    return $Relative
}

function Program-Names([string]$Root) {
    $names = [Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    foreach ($path in (Read-FileManifest (Join-Path $Root $manifestName)).Keys) { $null = $names.Add(($path -split '/')[0]) }
    foreach ($name in @($manifestName, 'Uninstall.exe')) { $null = $names.Add($name) }
    return ,$names
}

# Renaming the installation folder as a whole fails while any file below it is
# open without delete sharing, as a registered VM's disk or configuration can
# be, or while a process works in that folder. Moving its top-level entries
# one by one leaves kept folders and the folder itself in place. On failure
# every entry moved so far goes back.
function Move-TopLevel([string]$From, [string]$To, [string[]]$Keep, [switch]$RemoveEmptyTarget, [switch]$RemoveSource) {
    $programNames = Program-Names $From
    [IO.Directory]::CreateDirectory($To) | Out-Null
    $moved = [Collections.Generic.List[string]]::new()
    try {
        foreach ($entry in @(Get-ChildItem -LiteralPath $From -Force)) {
            if ($entry.Name -in $Keep) { continue }
            $script:blockedEntry = if ($programNames.Contains($entry.Name)) { 'program' }
                elseif ($entry.Name -eq 'Cage-preserved-files') { 'preserved' }
                elseif ($entry.Attributes -band [IO.FileAttributes]::ReparsePoint) { 'link' }
                else { 'personal' }
            $destination = Join-Path $To $entry.Name
            if (Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue) { throw 'The destination already has an entry of this name.' }
            if ($entry.Attributes -band [IO.FileAttributes]::Directory) { [IO.Directory]::Move($entry.FullName, $destination) }
            else { [IO.File]::Move($entry.FullName, $destination) }
            $moved.Add($entry.Name)
        }
        $script:blockedEntry = $null
        # A process can hold the staging directory itself open even after
        # all its children moved. On failure, restore still needs them here.
        if ($RemoveSource) {
            if (@(Get-ChildItem -LiteralPath $From -Force).Count) { throw '程序目录仍有未发布的文件，已保留待核对。' }
            [IO.Directory]::Delete($From)
        }
    } catch {
        $failure = $_
        for ($index = $moved.Count - 1; $index -ge 0; $index--) {
            $current = Get-Item -LiteralPath (Join-Path $To $moved[$index]) -Force
            $original = Join-Path $From $moved[$index]
            if ($current.Attributes -band [IO.FileAttributes]::Directory) { [IO.Directory]::Move($current.FullName, $original) }
            else { [IO.File]::Move($current.FullName, $original) }
        }
        if ($RemoveEmptyTarget -and !@(Get-ChildItem -LiteralPath $To -Force).Count) { [IO.Directory]::Delete($To) }
        throw $failure
    }
}

function Save-Transfer($Transfer) {
    $temporary = $Receipt + '.' + [guid]::NewGuid().ToString('N') + '.tmp'
    try {
        $Transfer | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $temporary -Encoding UTF8
        [IO.File]::Replace($temporary, $Receipt, [NullString]::Value)
    } finally { if (Test-Path -LiteralPath $temporary) { [IO.File]::Delete($temporary) } }
}

function Read-TransferReceipt {
    # Validate and hash the same receipt. If it changes before deletion,
    # Remove-MatchingFile leaves the replacement for the next recovery.
    $receiptStream = Open-ReadLocked $Receipt
    try {
        $hash = Stream-Hash $receiptStream
        $reader = [IO.StreamReader]::new($receiptStream, [Text.Encoding]::UTF8)
        try { $transfer = $reader.ReadToEnd() | ConvertFrom-Json } finally { $reader.Dispose() }
        return @{hash = $hash; transfer = $transfer}
    } finally { $receiptStream.Dispose() }
}

function Complete-Transfer {
    $record = Read-TransferReceipt
    $transfer = $record.transfer
    if ($transfer.kind -ne 'cage-installation' -or !(Test-Path -LiteralPath (Join-Path $Target $identityName))) { throw '安装目录尚未恢复，事务回执已保留。' }
    if ($transfer.backupPath -and (Test-Path -LiteralPath $transfer.backupPath)) { throw ('旧目录仍需恢复，事务回执已保留：' + $transfer.backupPath) }
    foreach ($entry in $transfer.moves) {
        if ($entry.state -eq 'absent') { continue }
        $relative = if ($entry.state -eq 'moved') { $entry.destination } else { $entry.path }
        if (!(Get-Item -LiteralPath (Join-Path $Target $relative) -Force -ErrorAction SilentlyContinue)) { throw ('个人文件尚未恢复，事务回执已保留：' + $relative) }
    }
    Remove-TransferReceipt $record.hash
}

function Remove-TransferReceipt([string]$Hash) {
    Remove-MatchingFile (Split-Path $Receipt -Parent) (Split-Path $Receipt -Leaf) $hash
    if (Test-Path -LiteralPath $Receipt) { throw '安装回执在完成期间发生变化，已保留待核对。' }
}

function Confirm-FreshPublication($Transfer) {
    # A previous build's receipt has no proof linking a vanished stage to
    # this directory. Even two installations of the same build are distinct.
    if ($Transfer.freshInstallId -isnot [string] -or $Transfer.freshInstallId -cnotmatch '\A[0-9a-f]{32}\z' -or
        $Transfer.freshManifestSha256 -isnot [string] -or $Transfer.freshManifestSha256 -cnotmatch '\A[0-9a-f]{64}\z') { throw $unresolved }
    $hash = $null
    $installed = Read-FileManifest (Join-Path $Target $manifestName) ([ref]$hash) $Transfer.freshInstallId
    if ($hash -cne $Transfer.freshManifestSha256) { throw $unresolved }
    foreach ($name in @($identityName, 'Uninstall.exe')) {
        $file = Get-Item -LiteralPath (Join-Path $Target $name) -Force
        if (!$installed.ContainsKey($name) -or $file.PSIsContainer -or ($file.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw $unresolved }
        $stream = Open-ReadLocked $file.FullName
        try { if ((Stream-Hash $stream) -cne $installed[$name]) { throw $unresolved } } finally { $stream.Dispose() }
    }
}

$Target = [IO.Path]::GetFullPath($Target).TrimEnd([IO.Path]::DirectorySeparatorChar)
foreach ($rootPath in @($Target, $Source)) {
    if (!$rootPath) { continue }
    $rootEntry = Get-Item -LiteralPath $rootPath -Force -ErrorAction SilentlyContinue
    if ($rootEntry -and $rootEntry.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw ('安装目录本身是文件系统链接，原文件已保留。请选择实际程序目录：' + $rootPath)
    }
}
if ($Operation -eq 'prepare') {
    $diagnosticStep = 'reading_new_manifest'
    if (Test-Path -LiteralPath $Receipt) { throw ('仍有未完成的安装事务，请保留并检查回执：' + $Receipt) }
    $current = Read-FileManifest (Join-Path $Target $manifestName)
    # Match UpdateInstaller.CopyTree. A previous legacy rollback recorded only
    # the identity and uninstaller, so this snapshot still contains old user data.
    $legacySnapshot = $LegacyTarget -and !($current.ContainsKey($identityName) -and $current.ContainsKey('Uninstall.exe') -and
        $current.ContainsKey('Cage.exe') -and $current.ContainsKey('resources/cage.exe'))
    if ($legacySnapshot) {
        $identity = Open-ReadLocked (Join-Path $Target $identityName)
        try { $current[$identityName] = Stream-Hash $identity } finally { $identity.Dispose() }
    }
    if (!$current.Count) { throw '新程序缺少有效文件清单，安装已停止。' }
    $diagnosticStep = 'reading_new_uninstaller'
    $uninstaller = Open-ReadLocked (Join-Path $Target 'Uninstall.exe')
    try { $current['Uninstall.exe'] = Stream-Hash $uninstaller } finally { $uninstaller.Dispose() }
    $transfers = [Collections.Generic.List[object]]::new()
    $moves = [Collections.Generic.List[object]]::new()
    $directories = @()
    $recovery = 'Cage-preserved-files/' + [guid]::NewGuid().ToString('N')
    $programDirectories = Directory-Paths @($current.Keys)
    if ($Source) { $Source = [IO.Path]::GetFullPath($Source).TrimEnd([IO.Path]::DirectorySeparatorChar) }
    if ($Source -and (Test-Path -LiteralPath $Source -PathType Container)) {
        $diagnosticStep = 'scanning_previous_installation'
        $previous = Read-FileManifest (Join-Path $Source $manifestName)
        $previousDirectories = Directory-Paths @($previous.Keys)
        $pending = [Collections.Generic.Queue[string]]::new()
        $pending.Enqueue($Source)
        while ($pending.Count) {
          foreach ($entry in Get-ChildItem -LiteralPath $pending.Dequeue() -Force) {
            # A fresh target may have changed while NSIS unpacked the payload.
            # There is no backup or transfer phase for this installation.
            if (!$Backup) { throw '目标目录已不为空，原文件已保留。请重新选择目录。' }
            $relative = Relative-Path $Source $entry.FullName
            if ($relative -in $KeepInPlace) { continue }
            $isLink = [bool]($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)
            $programContent = $previous.ContainsKey($relative) -or (
                $programDirectories.Contains((Split-Path $relative -Parent).Replace('\', '/')) -and
                ($entry.Extension -in @('.dll','.exe','.ocx','.sys','.pyd','.so','.dylib') -or $entry.Name -eq 'node_modules'))
            $hasOwnedChildren = $previousDirectories.Contains($relative)
            # Merge earlier recovery folders one level at a time. Moving the
            # whole directory conflicts with files preserved by this transaction,
            # whether they are staged during prepare or later during move.
            if ($relative -eq 'Cage-preserved-files' -and $entry.PSIsContainer -and !$isLink) {
                $archive = Join-Path $Target $relative
                if (!(Test-Path -LiteralPath $archive)) { [IO.Directory]::CreateDirectory($archive) | Out-Null }
            }
            # A legacy rollback snapshot also contains old personal files.
            # The failed candidate's manifest identifies its program paths, so
            # current personal content can return to its original location.
            if ($legacySnapshot -and $previous.Count -and !$programContent -and !$hasOwnedChildren -and
                $relative -notin @($manifestName, 'Cage-preserved-files')) {
                $oldCopy = Get-Item -LiteralPath (Join-Path $Target $relative) -Force -ErrorAction SilentlyContinue
                if ($oldCopy) {
                    $oldDestination = Join-Path $Target ($recovery + '/previous/' + $relative)
                    [IO.Directory]::CreateDirectory((Split-Path $oldDestination -Parent)) | Out-Null
                    if ($oldCopy.Attributes -band [IO.FileAttributes]::Directory) { [IO.Directory]::Move($oldCopy.FullName, $oldDestination) }
                    else { [IO.File]::Move($oldCopy.FullName, $oldDestination) }
                }
            }
            if ($isLink -or ($entry.PSIsContainer -and !$hasOwnedChildren -and !(Test-Path -LiteralPath (Join-Path $Target $relative) -PathType Container))) {
                $moves.Add(@{path = $relative; destination = (Preserved-Destination $relative $programContent); directory = ($entry.PSIsContainer -or [bool]($entry.Attributes -band [IO.FileAttributes]::Directory)); state = 'prepared'})
                continue
            }
            if ($entry.PSIsContainer) {
                $directories += $relative
                $pending.Enqueue($entry.FullName)
                continue
            }
            if (!$previous.ContainsKey($relative) -and !(Test-Path -LiteralPath (Join-Path $Target $relative)) -and $relative -ne $manifestName) {
                $moves.Add(@{path = $relative; destination = (Preserved-Destination $relative $programContent); directory = $false; state = 'prepared'})
                continue
            }
            $sourceStream = Open-ReadLocked $entry.FullName
            try {
                $hash = Stream-Hash $sourceStream
                if (($previous.ContainsKey($relative) -and $previous[$relative] -eq $hash) -or ($relative -eq $manifestName -and $previous.Count)) {
                    $transfers.Add(@{ path = $relative; sha256 = $hash; destination = $null })
                    continue
                }
                $path = Join-Path $Target $relative
                if (Test-Path -LiteralPath $path -PathType Leaf) {
                    $candidate = Open-ReadLocked $path
                    try { $same = (Stream-Hash $candidate) -eq $hash } finally { $candidate.Dispose() }
                    if ($same) {
                        $transfers.Add(@{ path = $relative; sha256 = $hash; destination = $relative })
                        continue
                    }
                }
                $moves.Add(@{path = $relative; destination = (Preserved-Destination $relative $programContent); directory = $false; state = 'prepared'})
            } finally { $sourceStream.Dispose() }
          }
        }
    }
    $diagnosticStep = 'writing_new_manifest'
    $files = @($current.Keys | Sort-Object | ForEach-Object { @{ path = $_; sha256 = $current[$_] } })
    $installedManifest = @{ version = 1; files = $files }
    # Bind the first-install receipt to the manifest that moves atomically
    # with the stage. Updates and rollback snapshots use a separate backup.
    if (!$Backup -and $Source) { $installedManifest.freshInstallId = [guid]::NewGuid().ToString('N') }
    $manifestPath = Join-Path $Target $manifestName
    $installedManifest | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $manifestPath -Encoding UTF8
    $diagnosticStep = 'writing_transaction_receipt'
    $record = @{kind = 'cage-installation'; version = 1; installPath = $Source; stagePath = $Target; backupPath = $Backup; files = @($transfers); directories = $directories; moves = @($moves); keepInPlace = @($KeepInPlace)}
    if ($installedManifest.freshInstallId) {
        $record.freshInstallId = $installedManifest.freshInstallId
        $stream = Open-ReadLocked $manifestPath
        try { $record.freshManifestSha256 = Stream-Hash $stream } finally { $stream.Dispose() }
    }
    $encoding = [Text.UTF8Encoding]::new($true)
    [byte[]]$bytes = $encoding.GetPreamble() + $encoding.GetBytes(($record | ConvertTo-Json -Depth 6))
    $temporary = $Receipt + '.' + [guid]::NewGuid().ToString('N') + '.tmp'
    try {
        $output = [IO.File]::Open($temporary, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
        try { $output.Write($bytes, 0, $bytes.Length); $output.Flush($true) } finally { $output.Dispose() }
        [IO.File]::Move($temporary, $Receipt)
    } finally { if (Test-Path -LiteralPath $temporary) { [IO.File]::Delete($temporary) } }
} elseif ($Operation -in @('move','restore')) {
    $diagnosticStep = 'moving_preserved_files'
    $transfer = Get-Content -LiteralPath $Receipt -Raw -Encoding UTF8 | ConvertFrom-Json
    $moves = @($transfer.moves)
    if ($Operation -eq 'restore') { [Array]::Reverse($moves) }
    foreach ($entry in $moves) {
        if ($Operation -eq 'restore' -and $entry.state -notin @('moving','moved')) { continue }
        $from = if ($Operation -eq 'move') { $entry.path } else { $entry.destination }
        $to = if ($Operation -eq 'move') { $entry.destination } else { $entry.path }
        $from = Join-Path $Source $from
        $to = Join-Path $Target $to
        if (!(Get-Item -LiteralPath $from -Force -ErrorAction SilentlyContinue)) {
            if ($Operation -eq 'restore' -and !(Get-Item -LiteralPath $to -Force -ErrorAction SilentlyContinue)) { throw ('待恢复的个人文件无法定位，回执已保留：' + $entry.path) }
            if ($Operation -eq 'move' -and $entry.state -eq 'prepared') { $entry.state = 'absent'; Save-Transfer $transfer }
            continue
        }
        [IO.Directory]::CreateDirectory((Split-Path $to -Parent)) | Out-Null
        if ($Operation -eq 'move') { $entry.state = 'moving'; Save-Transfer $transfer }
        $moved = $false
        try {
            if ($entry.directory) { [IO.Directory]::Move($from, $to) } else { [IO.File]::Move($from, $to) }
            $moved = $true
            $entry.state = if ($Operation -eq 'move') { 'moved' } else { 'restored' }
            Save-Transfer $transfer
        } catch {
            if ($Operation -eq 'move' -and !$moved) { $entry.state = 'failed'; Save-Transfer $transfer }
            throw
        }
    }
    if ($Operation -eq 'move' -and @($moves | Where-Object { $_.destination.StartsWith('Cage-preserved-files/') }).Count) {
        Write-Output ('同名修改或旧程序文件已保留在 ' + (Join-Path $Target 'Cage-preserved-files'))
    }
} elseif ($Operation -eq 'cleanup') {
    $diagnosticStep = 'verifying_previous_file_ownership'
    $transfer = Get-Content -LiteralPath $Receipt -Raw -Encoding UTF8 | ConvertFrom-Json
    # A reused folder can hold no old program file; @($null) would name one.
    $ownedPaths = [string[]]@(foreach ($entry in @($transfer.files)) { if ($entry.path) { $entry.path } })
    $actual = @(Read-Tree $Source $ownedPaths | Where-Object { !($_.Attributes -band [IO.FileAttributes]::ReparsePoint) } | ForEach-Object { Relative-Path $Source $_.FullName })
    foreach ($entry in $transfer.files) {
        if ($entry.path -notin $actual) { continue }
        try {
            if ($entry.destination) {
                $copy = Open-ReadLocked (Join-Path $Target $entry.destination)
                try { if ((Stream-Hash $copy) -ne $entry.sha256) { continue } } finally { $copy.Dispose() }
            }
            Remove-MatchingFile $Source $entry.path $entry.sha256
        } catch { Write-Output '安装期间变化或被占用的文件已保留在旧目录。' }
    }
    Remove-EmptyDirectories $Source $transfer.directories
    if (@(Get-ChildItem -LiteralPath $Source -Force).Count) {
        $recovery = Join-Path $Target ('Cage-preserved-files/late-' + [guid]::NewGuid().ToString('N'))
        [IO.Directory]::CreateDirectory((Split-Path $recovery -Parent)) | Out-Null
        [IO.Directory]::Move($Source, $recovery)
        Write-Output ('安装期间变化的文件已保留在 ' + $recovery)
    } else { [IO.Directory]::Delete($Source) }
    Complete-Transfer
} elseif ($Operation -eq 'detach') {
    # Source is the installation folder, Target the new backup folder.
    $diagnosticStep = 'detaching_previous_application'
    $transfer = Get-Content -LiteralPath $Receipt -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($transfer.kind -ne 'cage-installation' -or !$Source) { throw '安装事务回执无效，原安装目录已保留。' }
    if (Test-Path -LiteralPath $Target) { throw '备份目录已存在，原安装目录已保留。' }
    $Source = [IO.Path]::GetFullPath($Source).TrimEnd([IO.Path]::DirectorySeparatorChar)
    Move-TopLevel $Source $Target @($transfer.keepInPlace) -RemoveEmptyTarget
} elseif ($Operation -eq 'attach') {
    # Source is a complete program folder: the staged update, or the previous
    # application during a rollback. Target is the installation folder.
    $diagnosticStep = 'attaching_application'
    if (!$Source) { throw '缺少待发布的程序目录。' }
    $Source = [IO.Path]::GetFullPath($Source).TrimEnd([IO.Path]::DirectorySeparatorChar)
    Move-TopLevel $Source $Target @() -RemoveSource
} elseif ($Operation -eq 'complete') {
    $diagnosticStep = 'completing_transaction_receipt'
    Complete-Transfer
} elseif ($Operation -in @('cancel-fresh','recover-fresh')) {
    # A first-install rename cannot have moved any personal files. Never
    # cancel an update or rollback this way.
    $diagnosticStep = 'canceling_unpublished_installation'
    $unresolved = '无法确认首次安装是否已写入目标目录，事务回执已保留。'
    if ($Operation -eq 'recover-fresh') {
        $diagnosticStep = 'recovering_first_installation'
        if ($Receipt -ne ($Target + '.cage-installation.json') -or
            ((Get-Item -LiteralPath $Receipt -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw $unresolved }
    }
    $record = Read-TransferReceipt
    $transfer = $record.transfer
    if ($transfer.kind -isnot [string] -or $transfer.kind -cne 'cage-installation' -or
        ($transfer.version -isnot [int] -and $transfer.version -isnot [long]) -or $transfer.version -ne 1 -or
        $transfer.installPath -isnot [string] -or $transfer.installPath -ne $Target -or
        $transfer.stagePath -isnot [string] -or !$transfer.stagePath -or
        $transfer.backupPath -isnot [string] -or $transfer.backupPath -or
        $transfer.moves -isnot [array] -or $transfer.moves.Count -or
        $transfer.files -isnot [array] -or $transfer.files.Count -or
        $transfer.directories -isnot [array] -or $transfer.directories.Count) { throw $unresolved }
    if ($Operation -eq 'recover-fresh') {
        # The prior process is gone. The stage can only have been renamed
        # to the destination, never merged with it on a first installation.
        $Source = $transfer.stagePath
        if ([IO.Path]::GetDirectoryName($Source) -ne [IO.Path]::GetDirectoryName($Target) -or
            [IO.Path]::GetFullPath($Source) -ne $Source -or $Source -eq $Target) { throw $unresolved }
        $candidate = $Source
        try { $null = [IO.File]::GetAttributes($Source) } catch [IO.FileNotFoundException] { $candidate = $Target }
        $directory = Get-Item -LiteralPath $candidate -Force
        if (!$directory.PSIsContainer -or ($directory.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw $unresolved }
        $identity = Get-Item -LiteralPath (Join-Path $candidate $identityName) -Force
        if ($identity.PSIsContainer -or ($identity.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
            [IO.File]::ReadAllText($identity.FullName) -cne 'io.github.lee-xeo.claude-cage') { throw $unresolved }
        if ($candidate -eq $Target) {
            $diagnosticStep = 'verifying_published_installation'
            Confirm-FreshPublication $transfer
            # Leave all installed files in place. NSIS will run the ordinary
            # existing-install checks and register its own payload on retry.
            Remove-TransferReceipt $record.hash
            return
        }
        # NSIS can stop on either side of removing the empty destination.
        # Anything added there since the interruption needs manual review.
        $attributes = $null
        try { $attributes = [IO.File]::GetAttributes($Target) } catch [IO.FileNotFoundException] { }
        if ($null -ne $attributes -and
            (($attributes -band [IO.FileAttributes]::ReparsePoint) -or !($attributes -band [IO.FileAttributes]::Directory) -or
             @(Get-ChildItem -LiteralPath $Target -Force).Count)) { throw $unresolved }
    }
    if ($Source) { $Source = [IO.Path]::GetFullPath($Source).TrimEnd([IO.Path]::DirectorySeparatorChar) }
    if (!$Source -or $transfer.stagePath -ne $Source -or
        !(Test-Path -LiteralPath (Join-Path $Source $identityName) -PathType Leaf) -or
        (Test-Path -LiteralPath (Join-Path $Target $identityName))) { throw $unresolved }
    Remove-TransferReceipt $record.hash
    if ($Operation -eq 'recover-fresh') { Write-Output ('上次未发布的安装文件已保留在 ' + $Source) }
} else {
    # The payload list comes from this uninstaller's embedded build manifest.
    $diagnosticStep = 'reading_uninstall_manifest'
    $owned = Read-FileManifest $Manifest
    if (!$owned.Count) { throw '卸载文件清单无效，原文件已保留。' }
    $manifestHash = $null
    $installed = Read-FileManifest (Join-Path $Target $manifestName) ([ref]$manifestHash)
    if ($installed.Count) { $owned[$manifestName] = $manifestHash }
    if ($installed.ContainsKey('Uninstall.exe')) { $owned['Uninstall.exe'] = $installed['Uninstall.exe'] }
    $actual = @(Read-Tree $Target @($owned.Keys) | Where-Object { !($_.Attributes -band [IO.FileAttributes]::ReparsePoint) } | ForEach-Object { Relative-Path $Target $_.FullName })
    $diagnosticStep = 'deleting_verified_program_files'
    foreach ($relative in $owned.Keys) {
        if ($relative -notin @($identityName, $manifestName, 'Uninstall.exe') -and $relative -in $actual) {
            Remove-MatchingFile $Target $relative $owned[$relative]
        }
    }
    $directories = @()
    foreach ($relative in $owned.Keys) {
        $directory = Split-Path $relative -Parent
        while ($directory) { $directories += $directory.Replace('\', '/'); $directory = Split-Path $directory -Parent }
    }
    $diagnosticStep = 'removing_program_directories'
    Remove-EmptyDirectories $Target $directories
    # NSIS runs a temporary copy. Keep the registered launcher, its hash in
    # the installed manifest and the install ID available for a retry until
    # all other cleanup succeeds. Open the entire set before deleting any.
    $diagnosticStep = 'removing_uninstall_files'
    $pending = [ordered]@{}
    $windows = $env:OS -eq 'Windows_NT'
    if ($windows) { Initialize-VerifiedDeletion }
    try {
        # A mapped executable may deny deletion even after it opened. Try
        # the launcher before the manifest that supplies its hash on retry.
        foreach ($relative in @('Uninstall.exe', $manifestName, $identityName)) {
            if ($relative -notin $actual -or !$owned.ContainsKey($relative)) { continue }
            # Keep the identity when a project or a modified file remains.
            if ($relative -eq $identityName -and @(Get-ChildItem -LiteralPath $Target -Force | Where-Object {
                $_.Name -ne $identityName -and !$pending.Contains($_.Name)
            }).Count) { continue }
            $path = Join-Path $Target $relative
            if ($windows) { $pending[$relative] = [CageVerifiedFile]::Open($Target, $relative) }
            else { $pending[$relative] = Open-ReadLocked $path }
            if ((Stream-Hash $pending[$relative]) -ne $owned[$relative]) {
                if ($relative -eq $manifestName) { throw '卸载期间安装清单已变化，请重试。' }
                $pending[$relative].Dispose()
                $pending.Remove($relative)
                continue
            }
            if ($windows -and (Get-Item -LiteralPath $path -Force).IsReadOnly) { throw '卸载文件是只读文件，请检查权限后重试。' }
        }
        if ($windows) {
            [CageVerifiedFile]::DeleteUninstallFiles([IO.FileStream[]]$pending.Values)
        } else {
            foreach ($relative in $pending.Keys) { [IO.File]::Delete((Join-Path $Target $relative)) }
        }
    } finally { foreach ($stream in $pending.Values) { $stream.Dispose() } }
    # The launcher is gone. A held, protected or newly populated root must
    # not block NSIS from unregistering the app and retrying RMDir.
    try {
        if ([IO.Directory]::GetFileSystemEntries($Target).Length) {
            Write-Output ('用户新增或修改的文件已保留在 ' + $Target)
        } else { [IO.Directory]::Delete($Target) }
    } catch [IO.IOException], [UnauthorizedAccessException] {
        $code = $_.Exception.GetBaseException().HResult -band 0xffff
        if (!$windows -or $code -notin @(2, 3, 5, 32, 33, 145)) { throw }
        # Another process may already have removed the folder.
        if ($code -notin @(2, 3)) { Write-Output ('安装目录已保留：' + $Target) }
    }
}
