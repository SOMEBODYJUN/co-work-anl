# Thin adapters around Windows' own read-only queries; no background scanner.
function Get-WorkstationHardware {
    $notes = [Collections.Generic.List[string]]::new()
    $battery = @(Get-CimInstance Win32_Battery -ErrorAction SilentlyContinue | Select-Object Name,BatteryStatus,EstimatedChargeRemaining,EstimatedRunTime)
    $drives = @()
    try {
        $drives = @(Get-PhysicalDisk -ErrorAction Stop | ForEach-Object {
            $temperature = $null
            try { $temperature = ($_ | Get-StorageReliabilityCounter -ErrorAction Stop).Temperature } catch { }
            [pscustomobject]@{Name=$_.FriendlyName; Health=[string]$_.HealthStatus; Status=[string]$_.OperationalStatus; TemperatureC=$temperature}
        })
    } catch { $notes.Add('Storage health is unavailable for this device or account.') }
    $thermal = @()
    try {
        $thermal = @(Get-CimInstance -Namespace root/wmi -ClassName MSAcpi_ThermalZoneTemperature -ErrorAction Stop | ForEach-Object {
            [pscustomobject]@{Sensor=$_.InstanceName; TemperatureC=[math]::Round(($_.CurrentTemperature/10)-273.15,1)}
        })
    } catch { $notes.Add('ACPI thermal sensors are unavailable. No CPU temperature is inferred.') }
    if (-not $battery.Count) { $notes.Add('No battery is exposed by Windows.') }
    [pscustomobject]@{Time=[DateTimeOffset]::Now.ToString('o'); Batteries=$battery; Disks=$drives; AcpiThermalZones=$thermal; Notes=@($notes.ToArray())}
}

function Get-WorkstationNetwork {
    param([string]$Target,[int]$Port=443)
    $probe = $null
    if ($Target) {
        if ($Target -notmatch '^[A-Za-z0-9.:-]{1,253}$') { throw 'Provide one hostname or IP address, without a URL or command.' }
        $probe = Test-NetConnection -ComputerName $Target -Port $Port -WarningAction SilentlyContinue |
            Select-Object ComputerName,RemoteAddress,RemotePort,InterfaceAlias,TcpTestSucceeded
    }
    [pscustomobject]@{
        Time=[DateTimeOffset]::Now.ToString('o')
        Adapters=@(Get-NetAdapter | Select-Object Name,Status,LinkSpeed)
        Profiles=@(Get-NetConnectionProfile -ErrorAction SilentlyContinue | Select-Object Name,InterfaceAlias,NetworkCategory,IPv4Connectivity,IPv6Connectivity)
        Configuration=@(Get-NetIPConfiguration | ForEach-Object {
            [pscustomobject]@{Interface=$_.InterfaceAlias; IPv4=@($_.IPv4Address | Where-Object {$_} | ForEach-Object {$_.IPAddress}); Gateway=@($_.IPv4DefaultGateway | Where-Object {$_} | ForEach-Object {$_.NextHop}); Dns=@($_.DNSServer | Where-Object {$_} | ForEach-Object {$_.ServerAddresses})}
        })
        WifiInterfaces=@(& netsh.exe wlan show interfaces)
        SelectedEndpoint=$probe
    }
}

function Get-WorkstationDuplicates {
    param([Parameter(Mandatory=$true)][string]$Directory,[ValidateRange(1,50000)][int]$MaxFiles=5000)
    if (-not [IO.Path]::IsPathRooted($Directory)) { throw 'Choose one absolute ordinary folder.' }
    $root = Get-Item -LiteralPath $Directory -Force
    if (-not $root.PSIsContainer -or $root.FullName.TrimEnd('\') -eq [IO.Path]::GetPathRoot($root.FullName).TrimEnd('\')) {
        throw 'Choose a subfolder, not a disk root.'
    }
    $excluded = @('K70 PRO','qrxnote','.ssh','.obsidian','.gemini','.git','.venv','node_modules')
    $current = $root
    while ($null -ne $current) {
        if (($current.Attributes -band [IO.FileAttributes]::ReparsePoint) -or $current.Name -in $excluded) {
            throw 'Choose an ordinary folder outside protected or linked directories.'
        }
        $current = $current.Parent
    }
    $files = [Collections.Generic.List[object]]::new()
    $folders = [Collections.Generic.Stack[string]]::new()
    $folders.Push($root.FullName)
    $skipped = 0
    while ($folders.Count) {
        foreach ($item in (Get-ChildItem -LiteralPath ($folders.Pop()) -Force)) {
            if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -or $item.Name -in $excluded) { $skipped++; continue }
            if ($item.PSIsContainer) { $folders.Push($item.FullName); continue }
            if ($item.Length -gt 256MB) { $skipped++; continue }
            if ($files.Count -ge $MaxFiles) { throw "Folder exceeds the $MaxFiles file limit. Choose a narrower folder." }
            $files.Add($item)
        }
    }
    $groups = @()
    foreach ($sizeGroup in @($files.ToArray() | Group-Object Length | Where-Object Count -gt 1)) {
        $hashes = @($sizeGroup.Group | ForEach-Object {
            $sha = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
            $after = Get-Item -LiteralPath $_.FullName -Force
            if ($after.Length -ne $_.Length -or $after.LastWriteTimeUtc -ne $_.LastWriteTimeUtc) { throw 'A file changed during the preview; repeat after editing finishes.' }
            [pscustomobject]@{Path=$_.FullName; Bytes=$_.Length; Sha256=$sha}
        })
        foreach ($same in @($hashes | Group-Object Sha256 | Where-Object Count -gt 1)) {
            $groups += [pscustomobject]@{Bytes=$same.Group[0].Bytes; Sha256=$same.Name; Paths=@($same.Group.Path)}
        }
    }
    [pscustomobject]@{Folder=$root.FullName; ExaminedFiles=$files.Count; Skipped=$skipped; DuplicateGroups=$groups; Action='Preview only; no files changed. Hard links may appear as identical files.'}
}
