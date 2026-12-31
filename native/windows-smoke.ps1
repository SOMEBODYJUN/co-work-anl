# Ephemeral GitHub Windows runner only. Use the actual portable archive.
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') { throw 'Hosted CI only' }
Set-Location $PSScriptRoot
$dir = Join-Path $env:RUNNER_TEMP '隔离 部署'
New-Item -ItemType Directory -Force $dir, smoke | Out-Null
Expand-Archive -LiteralPath (Get-Item 'out/HarnessKit-*.zip').FullName -DestinationPath $dir
$package = (Get-Content ../delivery/native-packages.json -Raw | ConvertFrom-Json).packages | Where-Object { $_.id -eq 'gopeed' }
$zip = Join-Path $dir 'Gopeed.zip'
Invoke-WebRequest -Uri $package.url -OutFile $zip
if ((Get-FileHash $zip -Algorithm SHA256).Hash -ne $package.sha256) { throw 'Gopeed checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath "$dir/下载工具"
$go = (Get-ChildItem "$dir/下载工具" -Filter 'gopeed.exe' -File -Recurse | Select-Object -First 1).FullName
if (!$go) { throw 'Gopeed was not unpacked' }
$state = Join-Path $env:LOCALAPPDATA 'PersonalProxy'
New-Item -ItemType Directory -Force $state | Out-Null
@{gopeed=@{path=$go;version=$package.version}} | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 "$state/launch.json"
# Only the disposable runner may set a machine policy. Elevated WebView2
# ignores WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS and HKCU overrides.
if ($env:RUNNER_ENVIRONMENT -ne 'github-hosted' -or $env:GITHUB_ACTIONS -ne 'true') { throw 'Hosted CI only' }
. ./install-webview.ps1
$runtime = Get-WorkstationWebViewVersion
if (!$runtime) {
    $rec = ([IO.File]::ReadAllText($script:WebViewCatalog) | ConvertFrom-Json).files | Where-Object id -eq 'webview2'
    Invoke-WebRequest -Uri $rec.url -OutFile (Join-Path $dir $rec.file)
    $runtime = Install-WorkstationWebView -PayloadDir $dir
}
$privileged = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltinRole]::Administrator)
Write-Host "WebView2 runtime $runtime, elevated=$privileged"
$changes = @()
$proc = $null
$started = @()
$flags = '--remote-debugging-port=9394 --lang=zh-CN'
$env:HARNESSKIT_HOME = $dir
# Feed the exact, hash-pinned investigation method through the same separate
# manifest and personal "inherits" pointer as the real installation.
$config = Join-Path $dir '.gemini/config'
$methods = Join-Path $dir '研究 资料'
$skill = Join-Path $methods 'upstream/comprehensive-search'
[void][IO.Directory]::CreateDirectory($config)
[void][IO.Directory]::CreateDirectory($skill)
$upstream = (Get-Content ../delivery/professional.json -Raw | ConvertFrom-Json).sources | Where-Object id -eq 'comprehensive-search'
$expected = ($upstream.skills | Where-Object name -eq 'comprehensive-search').sha256
$source = 'https://raw.githubusercontent.com/ziyue085/comprehensive-search/' + $upstream.commit + '/SKILL.md'
$file = Join-Path $skill 'SKILL.md'
Invoke-WebRequest -Uri $source -OutFile $file -MaximumRetryCount 2
if ((Get-FileHash -LiteralPath $file).Hash -ne $expected) { throw 'Study reference checksum mismatch' }
$env:EXPECTED_SKILL_DIGEST = $expected
$manifest = Join-Path $methods 'antigravity.json'
@{entries=@(@{path=$skill})} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $manifest -Encoding utf8
@{inherits=@(@{path=$manifest})} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath "$config/skills.json" -Encoding utf8

$env:WEBVIEW2_USER_DATA_FOLDER = "$dir/Webview2"
$env:WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS = $flags
try {
    if ($privileged) {
        foreach ($view in @('Registry64','Registry32')) {
            $base = [Microsoft.Win32.RegistryKey]::OpenBaseKey('LocalMachine', $view)
            $key = $base.CreateSubKey('SOFTWARE\Policies\Microsoft\Edge\WebView2\AdditionalBrowserArguments')
            $base.Dispose()
            $name = 'HarnessKit.exe'
            $prior = $key.GetValue($name)
            $changes += @{Key=$key; Name=$name; Value=$prior}
            $key.SetValue($name, $flags, [Microsoft.Win32.RegistryValueKind]::String)
            Write-Host "Applied $view additional browser flags for $name on temporary CI machine"
        }
    }
    if (Get-NetTCPConnection -LocalPort 9394 -State Listen -ErrorAction SilentlyContinue) { throw 'Unexpected debug listener before launch' }
    if (Get-Process -Name gopeed -ErrorAction SilentlyContinue) { throw 'Unexpected Gopeed instance before launch' }
    $proc = Start-Process -FilePath "$dir/HarnessKit.exe" -WorkingDirectory $dir -PassThru -RedirectStandardError "$PWD/smoke/stderr.log"
    for ($i=0; $i -lt 60; $i++) {
        Start-Sleep -Milliseconds 350
        $proc.Refresh()
        if ($proc.HasExited) { throw "HarnessKit exited before startup. Exit=$($proc.ExitCode)" }
        if ($proc.MainWindowHandle -ne [IntPtr]::Zero) { break }
    }
    Write-Host "HarnessKit PID=$($proc.Id), HWND=$($proc.MainWindowHandle), title=$($proc.MainWindowTitle)"
    if ($proc.MainWindowHandle -eq [IntPtr]::Zero) { throw 'HarnessKit native window unavailable' }
    $children = Get-CimInstance Win32_Process -Filter "ParentProcessId=$($proc.Id) AND Name='msedgewebview2.exe'"
    foreach ($child in $children) {
        Write-Host "WebView2 child=$($child.ProcessId) CDP=$($child.CommandLine.Contains('--remote-debugging-port=9394'))"
    }
    node windows-smoke.cjs
    if ($LASTEXITCODE -ne 0) { throw 'WebView2 UI did not send launch request' }
    for ($i=0; $i -lt 40; $i++) {
        $started = @(Get-Process -Name gopeed -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $go })
        if ($started.Count) { break }
        Start-Sleep -Milliseconds 500
    }
    if (!$started.Count) { throw 'Gopeed launch failed' }
    $child = Get-CimInstance Win32_Process -Filter "ProcessId=$($started[0].Id)"
    if ($child.ParentProcessId -ne $proc.Id) { throw "Unexpected Gopeed parent $($child.ParentProcessId)" }
    Start-Sleep -Seconds 3
    $started[0].Refresh()
    if ($started[0].HasExited) { throw 'Gopeed exited immediately' }
    Write-Host "Native Gopeed PID=$($child.ProcessId), parent=$($child.ParentProcessId), HWND=$($started[0].MainWindowHandle)"
    Write-Host "Launch confirmed using $go"
} catch {
    if ($proc) {
        $proc.Refresh()
        Write-Host "HarnessKit process exited=$($proc.HasExited), HWND=$($proc.MainWindowHandle)"
        if ($proc.HasExited) { Write-Host "Exit=$($proc.ExitCode)" }
        Get-CimInstance Win32_Process -Filter "ParentProcessId=$($proc.Id)" | Select-Object Name,ProcessId,ParentProcessId | Format-Table
    }
    if (Test-Path smoke/stderr.log) { Get-Content -LiteralPath smoke/stderr.log -Tail 30 }
    throw
} finally {
    if ($proc -and !$proc.HasExited) { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue }
    if ($started) { $started | Stop-Process -Force -ErrorAction SilentlyContinue }
    [array]::Reverse($changes)
    foreach ($item in $changes) {
        if ($null -eq $item.Value) { $item.Key.DeleteValue($item.Name,$false) }
        else { $item.Key.SetValue($item.Name, $item.Value) }
        $item.Key.Dispose()
    }
}
