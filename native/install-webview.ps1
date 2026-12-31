# Microsoft Edge WebView2 Evergreen. Check the documented machine and user
# registrations before running the signed, unmodified offline installer.
$script:WebViewCatalog = Join-Path $PSScriptRoot '../delivery/native-ui.json'
function Get-WorkstationWebViewVersion {
    $client = 'SOFTWARE\Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}'
    foreach ($scope in @('LocalMachine','CurrentUser')) {
        $view = if ($scope -eq 'LocalMachine') { 'Registry32' } else { 'Registry64' }
        $base = [Microsoft.Win32.RegistryKey]::OpenBaseKey($scope, $view)
        $key = $null
        try {
            $key = $base.OpenSubKey($client)
            if ($null -ne $key) {
                $version = [version]'0.0.0.0'
                if ([version]::TryParse([string]$key.GetValue('pv'),[ref]$version) -and $version -gt [version]'0.0.0.0') {
                    return $version.ToString()
                }
            }
        } finally {
            if ($null -ne $key) { $key.Dispose() }
            $base.Dispose()
        }
    }
}

function Test-WorkstationWebViewPackage {
    param([Parameter(Mandatory=$true)][string]$PayloadDir)
    $catalog = [IO.File]::ReadAllText($script:WebViewCatalog) | ConvertFrom-Json
    $record = @($catalog.files | Where-Object { $_.id -eq 'webview2' })
    if ($record.Count -ne 1 -or $record[0].file -ne 'MicrosoftEdgeWebView2RuntimeInstallerX64.exe') { throw 'WebView2 离线资源未登记。' }
    $package = $record[0]
    $installer = Join-Path $PayloadDir $package.file
    if (![IO.File]::Exists($installer) -or (Get-Item -LiteralPath $installer).Length -ne $package.bytes -or
        (Get-FileHash -LiteralPath $installer -Algorithm SHA256).Hash -ne $package.sha256) {
        throw "WebView2 离线安装包校验失败。请重新取得 $installer"
    }
    $signature = Get-AuthenticodeSignature -LiteralPath $installer
    if ($signature.Status -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch '(^|,\s*)CN=Microsoft Corporation(,|$)') {
        throw "WebView2 安装包未通过 Microsoft Corporation 签名验证，已停止安装。$($signature.Status)"
    }
    return $installer
}

function Install-WorkstationWebView {
    [CmdletBinding()]
    param([Parameter(Mandatory=$true)][string]$PayloadDir)
    $ErrorActionPreference = 'Stop'
    $version = Get-WorkstationWebViewVersion
    if ($version) { return $version }
    $installer = Test-WorkstationWebViewPackage -PayloadDir $PayloadDir
    $proc = Start-Process -FilePath $installer -ArgumentList '/silent','/install' -Wait -PassThru
    for ($i = 0; $i -lt 20; ++$i) {
        $version = Get-WorkstationWebViewVersion
        if ($version) { return $version }
        Start-Sleep -Milliseconds 500
    }
    throw "WebView2 离线安装未完成，安装程序返回 $($proc.ExitCode)。请检查 Windows 应用安装策略并重试装配，暂不启动 HarnessKit。"
}
