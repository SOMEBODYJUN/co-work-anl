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
$env:HARNESSKIT_HOME = $dir
$env:WEBVIEW2_USER_DATA_FOLDER = "$dir/Webview2"
$env:WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS = '--remote-debugging-port=9394 --lang=zh-CN'
$proc = Start-Process -FilePath "$dir/HarnessKit.exe" -PassThru
try {
    node windows-smoke.cjs
    if ($LASTEXITCODE -ne 0) { throw 'WebView2 UI did not send launch request' }
    for ($i = 0; $i -lt 40; ++$i) {
        $started = @(Get-Process -Name gopeed -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $go })
        if ($started.Count -gt 0) { break }
        Start-Sleep -Milliseconds 500
    }
    if ($started.Count -eq 0) { throw 'Gopeed launch failed' }
    Start-Sleep -Seconds 3
    if (-not (Get-Process -Id $started[0].Id -ErrorAction SilentlyContinue)) { throw 'Gopeed exited immediately' }
    Write-Host "Launch confirmed using $go"
} finally {
    if ($proc -and -not $proc.HasExited) { Stop-Process -Id $proc.Id -Force }
    if ($started) { $started | Stop-Process -Force -ErrorAction SilentlyContinue }
}
