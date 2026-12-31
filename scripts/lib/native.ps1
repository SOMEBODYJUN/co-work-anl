# Windows PowerShell 5.1, x64. Dot-source once. No path/profile edits, background jobs or user secrets.
$script:PPNativeCatalogPath = Join-Path $PSScriptRoot '../../delivery/native-packages.json'

function Get-NativePackage {
    param([string] $Id)
    $catalog = Get-Content -LiteralPath $script:PPNativeCatalogPath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($catalog.schema -ne 1) { throw 'Unsupported native package index.' }
    if (-not $Id) { return $catalog.packages }
    $matchesById = @($catalog.packages | Where-Object { $_.id -eq $Id })
    if ($matchesById.Count -ne 1) { throw "Unknown native package: $Id" }
    return $matchesById[0]
}

function Test-NativeFile {
    param([string] $Path, [long] $Bytes, [string] $Sha256)
    if (-not [IO.File]::Exists($Path)) { return $false }
    if ($Bytes -gt 0 -and (Get-Item -LiteralPath $Path).Length -ne $Bytes) { return $false }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash -eq $Sha256
}

function Get-NativeRoot {
    param($Package, [string] $PackagesDir)
    # Gopeed stores its task database next to gopeed.exe. Keep desktop paths stable
    # across release bumps so an update cannot silently create a second, empty profile.
    if ($Package.id -in @('gopeed','localsend','syncclipboard','everything')) {
        return Join-Path $PackagesDir ("personal-proxy\{0}" -f $Package.id)
    }
    return Join-Path $PackagesDir ("personal-proxy\{0}-{1}" -f $Package.id, $Package.version)
}

function Get-HermesLaunch {
    param($Package)
    $identity = $Package.packageIdentity
    foreach ($item in @(Get-AppxPackage -Name $identity.name -ErrorAction Stop)) {
        if ($item.Publisher -ne $identity.publisher) { throw 'Hermes app identity belongs to a different publisher.' }
        if ($item.Status -ne 'Ok' -or $item.IsDevelopmentMode) { throw 'Check existing Hermes registration in Windows Settings.' }
        if ([version]$item.Version -ge [version]$identity.version) {
            return "shell:AppsFolder\$($item.PackageFamilyName)!$($Package.entry)"
        }
    }
}

function Find-NativeExisting {
    param($Package, [string]$PackagesDir)
    # No command resolution through the caller's arbitrary PATH. Do not run sandbox shims.
    $local = [Environment]::GetFolderPath([Environment+SpecialFolder]::LocalApplicationData)
    $programs = [Environment]::GetFolderPath([Environment+SpecialFolder]::ProgramFiles)
    $names = @{
        'gopeed' = 'Gopeed\gopeed.exe'
        'syncclipboard' = 'SyncClipboard\SyncClipboard.exe'
        'localsend' = 'LocalSend\localsend_app.exe'
        'everything' = 'Everything\Everything.exe'
        'rclone' = 'rclone\rclone.exe'
        'ripgrep' = 'ripgrep\rg.exe'
        'node' = 'nodejs\node.exe'
        'docker' = 'Docker\Docker\Docker Desktop.exe'
    }
    $candidates = @()
    $relative = $names[$Package.id]
    if ($relative) {
        $candidates += (Join-Path $programs $relative)
        $candidates += (Join-Path $local "Programs\$relative")
        $candidates += (Join-Path $local $relative)
    }
    if ($Package.id -in @('gopeed','syncclipboard','localsend','everything')) {
        $baseName = [IO.Path]::GetFileName($relative)
        if ($PackagesDir) { $candidates += Join-Path $PackagesDir $relative }
        foreach ($scope in @('HKCU:', 'HKLM:')) {
            $regPath = "$scope\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\$baseName"
            $reg = Get-Item -LiteralPath $regPath -ErrorAction SilentlyContinue
            if ($reg) {
                $path = ([string]$reg.GetValue('')).Trim('"')
                if ($path -match '^[a-zA-Z]:\\' -and [IO.Path]::GetFileName($path) -eq $baseName) { $candidates += $path }
            }
        }
    }
    if ($Package.id -eq 'docker') { $candidates += (Join-Path $local 'Programs\DockerDesktop\Docker Desktop.exe') }
    if ($Package.id -eq 'uv') {
        $candidates += (Join-Path ([Environment]::GetFolderPath('UserProfile')) '.local\bin\uv.exe')
    }
    if ($Package.id -eq 'python') {
        # Only a compatible host-wide CPython with the same wheel ABI. Private venvs are never candidates.
        $candidates += (Join-Path $programs 'Python312\python.exe')
    }
    if ($Package.id -eq 'hermes') { return Get-HermesLaunch $Package }
    foreach ($p in $candidates) {
        if (-not [IO.File]::Exists($p)) { continue }
        if ($Package.id -eq 'docker') { return $p }
        $info = [Diagnostics.FileVersionInfo]::GetVersionInfo($p)
        if ($Package.id -in @('uv','ripgrep','rclone')) {
            if (Test-NativeFile $p 0 $Package.entrySha256) { return $p }
            continue
        }
        $installed = [version]::new($info.FileMajorPart,$info.FileMinorPart,$info.FileBuildPart,$info.FilePrivatePart)
        $minimum = [version]($Package.version.Split('+')[0])
        if ($Package.id -eq 'python') {
            if ($installed.Major -ne 3 -or $installed.Minor -ne 12) { continue }
            $probe = & $p -I -S -c "import sys,struct;print(sys.version_info[:3]>=(3,12,16) and sys.version_info[:2]==(3,12) and struct.calcsize('P')==8 and sys.prefix==sys.base_prefix)"
            if ($LASTEXITCODE -eq 0 -and $probe -eq 'True') { return $p }
            continue
        }
        if ($Package.id -eq 'node') {
            if ($installed.Major -ne 24 -or $installed -lt $minimum -or -not [IO.File]::Exists((Join-Path (Split-Path $p) 'npm.cmd'))) { continue }
            $probe = & $p -p 'process.arch'
            if ($LASTEXITCODE -eq 0 -and $probe -eq 'x64') { return $p }
            continue
        }
        if ($installed -ge $minimum) { return $p }
        # Existing GUI state may live next to the executable. Avoid creating a parallel user profile.
        Write-Warning "Detected existing $($Package.id) at $p ($installed). Check compatibility and update through its native UI."
        if ($installed.Major -ge 1 -and ($Package.id -ne 'gopeed' -or $installed.Major -ge 2)) { return $p }
    }
}

function Resolve-NativePackage {
    param([Parameter(Mandatory=$true)][string]$Id, [string]$PackagesDir='D:\Tools\packages')
    $pkg = Get-NativePackage $Id
    if ($pkg.kind -in @('zip','tgz')) {
        $root = Get-NativeRoot $pkg $PackagesDir
        $entry = Join-Path $root $pkg.entry
        $receipt = Join-Path $root '.personal-proxy.sha256'
        if ([IO.File]::Exists($receipt) -and [IO.File]::ReadAllText($receipt).Trim() -eq $pkg.sha256 -and
            (Test-NativeFile $entry 0 $pkg.entrySha256)) { return $entry }
    }
    if ($pkg.kind -in @('zip','tgz','msixbundle','installer')) { return Find-NativeExisting $pkg $PackagesDir }
}

function Expand-NativePortable {
    param($Package, [string]$Archive, [string]$PackagesDir)
    $ErrorActionPreference = 'Stop'
    if (-not (Test-NativeFile $Archive $Package.bytes $Package.sha256)) { throw "Missing or corrupt input: $Archive" }
    $root = Get-NativeRoot $Package $PackagesDir
    if (Test-Path -LiteralPath $root) {
        throw "Existing files differ from the managed version at $root. Preserve settings and use the app's updater or another -PackagesDir."
    }
    $stage = $root + '.stage-' + [guid]::NewGuid().ToString('N')
    [IO.Directory]::CreateDirectory($stage) | Out-Null
    try {
        # Use Windows 11's built-in bsdtar. It handles paths longer than Expand-Archive on PS 5.1.
        $tar = Join-Path $env:SystemRoot 'System32\tar.exe'
        if (-not [IO.File]::Exists($tar)) { throw 'Windows tar.exe is required.' }
        # Windows inbox bsdtar can misdecode non-ASCII argv under a legacy code page.
        # CreateProcessW still sets a Unicode working directory correctly. Pass only an
        # ASCII relative archive name; .NET handles both original and staging paths.
        $localArchive = '.pp-input-' + [guid]::NewGuid().ToString('N') + '.archive'
        [IO.File]::Copy($Archive, (Join-Path $stage $localArchive), $false)
        Push-Location -LiteralPath $stage
        try {
            & $tar '-xf' $localArchive
            if ($LASTEXITCODE -ne 0) { throw "Extraction failed for $Archive" }
        } finally { Pop-Location }
        [IO.File]::Delete((Join-Path $stage $localArchive))
        $entry = Join-Path $stage $Package.entry
        if (-not (Test-NativeFile $entry 0 $Package.entrySha256)) { throw "Invalid installed executable: $entry" }
        if ($Package.id -eq 'everything') {
            # Apply the publisher's native exclusion before the first index is built.
            # This branch only creates a new portable instance, never edits an existing one.
            $settings = Join-Path (Split-Path $entry) 'Everything.ini'
            if ([IO.File]::Exists($settings)) { throw 'Unexpected bundled Everything user configuration.' }
            $initial = "[Everything]`r`napp_data=0`r`nexclude_list_enabled=1`r`nexclude_folders=D:\K70 PRO`r`n"
            [IO.File]::WriteAllText($settings, $initial, (New-Object Text.UTF8Encoding($true)))
        }
        [IO.File]::WriteAllText((Join-Path $stage '.personal-proxy.sha256'), $Package.sha256)
        [IO.Directory]::Move($stage,$root)
        return Join-Path $root $Package.entry
    } finally {
        if ([IO.Directory]::Exists($stage)) { [IO.Directory]::Delete($stage,$true) }
    }
}

function Receive-NativeRange {
    param([uri] $Uri, [long] $Start, [int] $Count, [long] $Total, [string] $Route)
    if ($Uri.Scheme -ne 'https') { throw 'Expected HTTPS for original publisher download.' }
    $req = [Net.HttpWebRequest]::Create($Uri)
    $req.Method = 'GET'
    $req.UserAgent = 'PersonalProxy-Installer/3.3'
    $req.AllowAutoRedirect = $false
    $req.Timeout = 90000
    $req.ReadWriteTimeout = 90000
    if ($Route -eq 'Direct') { $req.Proxy = $null }
    $last = $Start + $Count - 1
    $req.AddRange([long]$Start, [long]$last)
    $resp = $req.GetResponse()
    try {
        if ([int]$resp.StatusCode -ne 206 -or $resp.Headers['Content-Range'] -ne "bytes $Start-$last/$Total") {
            throw "Publisher returned an unexpected range for $Start-$last."
        }
        $read = 0
        $stream = $resp.GetResponseStream()
        $data = New-Object byte[] $Count
        while ($read -lt $Count) {
            $n = $stream.Read($data,$read,$Count-$read)
            if ($n -lt 1) { throw "Interrupted at byte $($Start+$read)." }
            $read += $n
        }
        return ,$data
    } finally { $resp.Dispose() }
}

function Get-NativeChunkDigest {
    param([byte[]] $Data)
    $hash = [Security.Cryptography.SHA256]::Create()
    try { return [BitConverter]::ToString($hash.ComputeHash($Data)).Replace('-','').ToLowerInvariant() }
    finally { $hash.Dispose() }
}

function Receive-NativeOfficial {
    param($Package, [string] $PayloadDir, [ValidateSet('System','Direct')][string] $NetworkRoute='System')
    $ErrorActionPreference = 'Stop'
    if ($Package.delivery -ne 'official') { throw 'Only marked official continuations can fetch from the network.' }
    [IO.Directory]::CreateDirectory($PayloadDir) | Out-Null
    $target = Join-Path $PayloadDir $Package.file
    if (Test-NativeFile $target $Package.bytes $Package.sha256) { return $target }
    if (Test-Path -LiteralPath $target) { throw "Unexpected file at $target. Move it aside and resume." }
    $tmp = "$target.pp-$($Package.sha256.Substring(0,12)).partial"
    $f = [IO.File]::Open($tmp,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
    $limit = [int]$Package.chunkSize
    try {
        $total = [long]$Package.bytes
        $expectedCount = [int][math]::Ceiling($total / [double]$Package.chunkSize)
        if (@($Package.chunkSha256).Count -ne $expectedCount) { throw 'Invalid chunk index.' }
        for ($i=0; $i -lt $expectedCount; $i++) {
            [long]$start = [long]$i * $Package.chunkSize
            $size = [int][math]::Min([long]$Package.chunkSize,[long]($total-$start))
            $digest = $Package.chunkSha256[$i]
            Write-Progress -Activity "Official $($Package.id)" -Status "$($i+1)/$expectedCount" -PercentComplete (100*$i/$expectedCount)
            $chunk = New-Object byte[] $size
            if ($f.Length -ge $start+$size) {
                $f.Position = $start
                if ($f.Read($chunk,0,$size) -eq $size -and (Get-NativeChunkDigest $chunk) -eq $digest) { continue }
            }
            # A failed larger request switches to small ranges, without changing proxy/system settings.
            for ($round=1; $round -le 2; $round++) {
                $filled = 0
                $failures = 0
                while ($filled -lt $size) {
                    $count = [math]::Min([int]$limit,[int]($size-$filled))
                    try {
                        $segment = Receive-NativeRange $Package.url ($start+$filled) $count $total $NetworkRoute
                        [Buffer]::BlockCopy($segment,0,$chunk,$filled,$count)
                        $filled += $count
                        $failures = 0
                    } catch {
                        $failures++
                        $limit = [math]::Min([int]$limit,1048576)
                        if ($failures -ge 4) { throw }
                        Start-Sleep -Seconds $failures
                    }
                }
                if ((Get-NativeChunkDigest $chunk) -eq $digest) { break }
                if ($round -eq 2) { throw "Publisher chunk $i does not match the pinned artifact." }
            }
            $f.Position = $start
            $f.Write($chunk,0,$size)
            $f.Flush()
        }
        $f.SetLength($total)
    } finally {
        $f.Dispose()
        Write-Progress -Activity "Official $($Package.id)" -Completed
    }
    if (-not (Test-NativeFile $tmp $Package.bytes $Package.sha256)) { throw "Final SHA-256 failed for $tmp" }
    [IO.File]::Move($tmp,$target)
    return $target
}

function Assert-HermesManifest {
    param([string]$Path, $Package)
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [IO.Compression.ZipFile]::OpenRead($Path)
    try {
        $signature = $archive.GetEntry('AppxSignature.p7x')
        $manifest = $archive.GetEntry('AppxMetadata/AppxBundleManifest.xml')
        if (-not $manifest -or -not $signature -or $signature.Length -le 4) { throw 'Unsigned or malformed MSIXBundle.' }
        $reader = New-Object IO.StreamReader($manifest.Open())
        try { [xml]$doc = $reader.ReadToEnd() } finally { $reader.Dispose() }
        $wanted = $Package.packageIdentity
        $identity = $doc.Bundle.Identity
        $inner = $doc.Bundle.Packages.Package
        if (($identity.Name -cne $wanted.name) -or ($identity.Publisher -cne $wanted.publisher) -or
            ($identity.Version -cne $wanted.version) -or ($inner.Architecture -ne 'x64') -or
            ($inner.Version -cne $wanted.version) -or ($inner.Type -ne 'application')) {
            throw 'Unexpected Hermes identity, publisher, architecture, or version.'
        }
    } finally { $archive.Dispose() }
}

function Install-HermesDesktop {
    param($Package, [string] $Path)
    $ErrorActionPreference = 'Stop'
    Assert-HermesManifest $Path $Package
    # Windows deployment enforces MSIX signature, trust chain and publisher matching even
    # where the PowerShell Authenticode provider lacks a SIP for the bundle file type.
    $signature = Get-AuthenticodeSignature -LiteralPath $Path
    if ($signature.Status -eq 'Valid') {
        if ($signature.SignerCertificate.GetNameInfo('SimpleName',$false) -ne 'Nous Research Inc.') {
            throw 'Unexpected signer of Hermes Desktop.'
        }
    } elseif ($signature.Status -ne 'NotSupportedFileFormat') {
        throw "Hermes Authenticode validation: $($signature.StatusMessage)"
    }
    Add-AppxPackage -Path $Path -ErrorAction Stop
    $launch = Get-HermesLaunch $Package
    if (-not $launch) { throw 'Windows did not register the expected signed Hermes package.' }
    return $launch
}

function Install-DockerDesktop {
    param($Package, [string] $Path)
    $ErrorActionPreference = 'Stop'
    $sig = Get-AuthenticodeSignature -LiteralPath $Path
    if ($sig.Status -ne 'Valid' -or $sig.SignerCertificate.GetNameInfo('SimpleName',$false) -ne $Package.publisher) {
        throw "Docker Desktop signer validation failed ($($sig.Status))."
    }
    # Per-user installation leaves agreement acceptance to first launch. No --always-run-service.
    $argsList = @('install','--user','--backend=wsl-2','--quiet','--disable-analytics')
    $proc = Start-Process -FilePath $Path -ArgumentList $argsList -Wait -PassThru
    if ($proc.ExitCode -eq 3010) { throw 'Docker installation needs a Windows restart. Resume setup after restarting.' }
    if ($proc.ExitCode -ne 0) { throw "Docker installer exited with code $($proc.ExitCode)." }
    $desktop = Find-NativeExisting $Package
    if (-not $desktop) { throw 'Docker Desktop executable was not found after installation.' }
    return $desktop
}

function Install-NativePackages {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory=$true)][string]$PayloadDir,
        [string]$PackagesDir='D:\Tools\packages',
        [string[]]$Ids,
        [ValidateSet('System','Direct')][string]$NetworkRoute='System',
        [switch]$Offline
    )
    $ErrorActionPreference = 'Stop'
    if ($env:OS -ne 'Windows_NT' -or -not [Environment]::Is64BitProcess -or $env:PROCESSOR_ARCHITECTURE -ne 'AMD64') {
        throw 'Run from the Windows x64 host PowerShell, outside any isolated agent sandbox.'
    }
    if ($PackagesDir -notmatch '^[A-Za-z]:[\\/]') { throw 'Use an absolute installation directory.' }
    $PayloadDir = (Resolve-Path -LiteralPath $PayloadDir).ProviderPath
    if (-not $PSBoundParameters.ContainsKey('Ids')) {
        $Ids = @((Get-NativePackage | Where-Object { $_.default }).id)
    }
    $installed = @{}
    foreach ($id in $Ids) {
        $pkg = Get-NativePackage $id
        if (-not ($pkg.kind -in @('zip','tgz','msixbundle','installer'))) { throw "Not a Windows installer: $id" }
        $current = Resolve-NativePackage -Id $id -PackagesDir $PackagesDir
        if ($current) {
            $installed[$id] = $current
            continue
        }
        $archive = Join-Path $PayloadDir $pkg.file
        if ($pkg.delivery -eq 'official') {
            $version = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
            if ([int]$version.CurrentBuildNumber -lt $pkg.minBuild) { throw "$id requires Windows build $($pkg.minBuild) or newer." }
            if ($id -eq 'docker') {
                $wsl = Join-Path $env:SystemRoot 'System32\wsl.exe'
                if (-not (Test-Path -LiteralPath $wsl)) { throw 'WSL 2.1.5 or newer is required. Existing distributions are left untouched.' }
                $wslOutput = ((& $wsl --version | Out-String) -replace [char]0,'')
                $v = [regex]::Match($wslOutput,'\d+\.\d+\.\d+(\.\d+)?')
                if ($LASTEXITCODE -ne 0 -or -not $v.Success -or [version]$v.Value -lt [version]'2.1.5') {
                    throw 'Check the host WSL version (minimum 2.1.5). No WSL settings were changed.'
                }
            }
            if ($Offline) {
                if (-not (Test-NativeFile $archive $pkg.bytes $pkg.sha256)) {
                    throw "Offline mode needs an original, verified publisher package: $archive"
                }
            } else {
                $archive = Receive-NativeOfficial $pkg $PayloadDir $NetworkRoute
            }
            if ($id -eq 'hermes') { $installed[$id] = Install-HermesDesktop $pkg $archive }
            elseif ($id -eq 'docker') { $installed[$id] = Install-DockerDesktop $pkg $archive }
            else { throw "Unknown publisher installer: $id" }
        } else {
            $installed[$id] = Expand-NativePortable $pkg $archive $PackagesDir
        }
    }
    return $installed
}
