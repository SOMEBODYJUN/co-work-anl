# Native interactive handoff only. Hermes, Gopeed and Android own their credentials.
[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)]
    [ValidateSet('Host','Health','Network','Duplicates','Phone','Mirror','Gopeed','GopeedTest','Weixin','GatewayStatus','GatewayRun')]
    [string]$Action,
    [ValidateRange(1,65535)][int]$GopeedPort,
    [string]$AdbPath,
    [string]$Directory,
    [string]$Target,
    [ValidateRange(1,65535)][int]$Port=443,
    [ValidateRange(1,50000)][int]$MaxFiles=5000,
    [switch]$Control,
    [string]$PackagesDir='D:\Tools\packages'
)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT' -or $env:PROCESSOR_ARCHITECTURE -ne 'AMD64') {
    throw 'Run in the Windows x64 host session.'
}
. (Join-Path $PSScriptRoot 'lib\native.ps1')
. (Join-Path $PSScriptRoot 'lib\device_queries.ps1')

switch ($Action) {
    'Health' { Get-WorkstationHardware | ConvertTo-Json -Depth 6; return }
    'Network' { Get-WorkstationNetwork -Target $Target -Port $Port | ConvertTo-Json -Depth 6; return }
    'Duplicates' {
        if (-not $Directory) { throw 'Pass -Directory with the folder to preview.' }
        Get-WorkstationDuplicates -Directory $Directory -MaxFiles $MaxFiles | ConvertTo-Json -Depth 6
        return
    }
}

if ($Action -eq 'Host') {
    $os = Get-CimInstance -ClassName Win32_OperatingSystem
    $loads = Get-Process | Sort-Object -Property WorkingSet64 -Descending | Select-Object -First 5
    [pscustomobject]@{
        Time = [DateTimeOffset]::Now.ToString('o')
        System = $os.Caption
        Build = $os.BuildNumber
        FreeMemoryGiB = [math]::Round($os.FreePhysicalMemory/1MB,2)
        FreeDriveGiB = @(Get-PSDrive -PSProvider FileSystem | Where-Object { $_.Name -in @('C','D') } |
            ForEach-Object { [pscustomobject]@{Drive=$_.Name; Free=[math]::Round($_.Free/1GB,2)} })
        LargestProcessesMiB = @($loads | ForEach-Object { [pscustomobject]@{Name=$_.ProcessName; MiB=[math]::Round($_.WorkingSet64/1MB,1)} })
    } | ConvertTo-Json -Depth 4
    return
}
if ($Action -in @('Phone','Mirror')) {
    $scrcpy = Resolve-NativePackage -Id scrcpy -PackagesDir $PackagesDir
    if (-not $AdbPath -and $env:ADB -and [IO.File]::Exists($env:ADB)) { $AdbPath = $env:ADB }
    if (-not $AdbPath) {
        $adbRoots = @($env:ANDROID_HOME, $env:ANDROID_SDK_ROOT, (Join-Path $env:LOCALAPPDATA 'Android\Sdk'))
        foreach ($root in $adbRoots) {
            if (-not $root) { continue }
            $candidate = Join-Path $root 'platform-tools\adb.exe'
            if ([IO.File]::Exists($candidate)) { $AdbPath = $candidate; break }
        }
    }
    if (-not $AdbPath -and $scrcpy) { $AdbPath = Join-Path (Split-Path $scrcpy) 'adb.exe' }
    if (-not $AdbPath -or -not [IO.Path]::IsPathRooted($AdbPath) -or
        [IO.Path]::GetFileName($AdbPath) -ne 'adb.exe' -or -not [IO.File]::Exists($AdbPath)) {
        throw 'Complete the portable scrcpy installation or pass -AdbPath with your existing adb.exe.'
    }
    if ($Action -eq 'Mirror') {
        if (-not $scrcpy) { throw 'Complete the portable scrcpy installation first.' }
        $previous = $env:ADB
        try {
            $env:ADB = $AdbPath
            $arguments = @('--pause-on-exit=if-error')
            if (-not $Control) { $arguments += @('--no-control','--no-audio') }
            Start-Process -FilePath $scrcpy -ArgumentList $arguments -WorkingDirectory (Split-Path $scrcpy) | Out-Null
        } finally { $env:ADB = $previous }
        return
    }
    $devices = @(& $AdbPath devices)
    if ($LASTEXITCODE -ne 0) { throw 'ADB did not return a device list.' }
    # Do not echo serial numbers or automatically authorize, pair, install, or pull files.
    [pscustomobject]@{
        Ready = @($devices | Where-Object { $_ -match '\sdevice\s*$' }).Count
        WaitingForOwner = @($devices | Where-Object { $_ -match '\sunauthorized\s*$' }).Count
        Offline = @($devices | Where-Object { $_ -match '\soffline\s*$' }).Count
    }
    return
}

if (-not (Resolve-NativePackage -Id hermes -PackagesDir $PackagesDir)) { throw 'Install the official Hermes package first.' }
$cli = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps\hermes.exe'
if (-not (Test-Path -LiteralPath $cli)) { throw 'Enable the official Hermes execution alias in Windows Settings.' }
switch ($Action) {
    'Gopeed' {
        if (-not $PSBoundParameters.ContainsKey('GopeedPort')) { throw 'Provide -GopeedPort from the native API settings.' }
        $app = Resolve-NativePackage -Id gopeed -PackagesDir $PackagesDir
        if (-not $app) { throw 'Start Gopeed 2.x first.' }
        $listeners = @(Get-NetTCPConnection -LocalPort $GopeedPort -State Listen)
        if (-not $listeners.Count) { throw 'No local Gopeed API on the specified port.' }
        foreach ($l in $listeners) {
            $owner = Get-Process -Id $l.OwningProcess
            if ($l.LocalAddress -notin @('127.0.0.1','::1') -or $owner.Path -ne $app) {
                throw 'Expected a loopback-only listener owned by the selected Gopeed executable.'
            }
        }
        $url = "http://127.0.0.1:$GopeedPort/mcp"
        $req = [Net.HttpWebRequest]::Create($url)
        $req.Method = 'POST'
        $req.Timeout = 5000
        $req.Proxy = $null
        $req.AllowAutoRedirect = $false
        $req.ContentType = 'application/json'
        $req.Accept = 'application/json, text/event-stream'
        $data = [Text.Encoding]::UTF8.GetBytes('{"jsonrpc":"2.0","method":"tools/list","params":{},"id":1}')
        $req.ContentLength = $data.Length
        $stream = $req.GetRequestStream()
        try { $stream.Write($data,0,$data.Length) } finally { $stream.Dispose() }
        try { $resp = $req.GetResponse() }
        catch [Net.WebException] { $resp = $_.Exception.Response; if (-not $resp) { throw } }
        try {
            if ([int]$resp.StatusCode -ne 401) {
                throw 'Enable MCP and API-token authentication in Gopeed before connecting.'
            }
        } finally { $resp.Dispose() }
        # Hermes prompts directly. Neither this script nor command history receives a key.
        & $cli mcp add gopeed --url $url --auth header
        if ($LASTEXITCODE -ne 0) { throw 'Hermes did not save the server.' }
        & $cli mcp test gopeed
    }
    'GopeedTest' { & $cli mcp test gopeed }
    'Weixin' { & $cli gateway setup }
    'GatewayStatus' { & $cli gateway status }
    'GatewayRun' { & $cli gateway run }
}
if ($LASTEXITCODE -ne 0) { throw "Hermes returned code $LASTEXITCODE for $Action." }
