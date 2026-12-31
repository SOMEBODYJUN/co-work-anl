# Windows PowerShell 5.1. The release builder embeds the exact catalog checksum.
[CmdletBinding()]
param(
    [string]$PayloadDir = 'D:\AIOS\packages',
    [string]$InstallRoot = 'D:\AIOS\PersonalProxy',
    [string]$PackagesDir = 'D:\Tools\packages',
    [string]$SkillsRoot = 'D:\AIOS\Skills',
    [string]$PersonalRoot = 'D:\Personal',
    [string]$ConfigRoot,
    [ValidateSet('System','Direct')][string]$NetworkRoute = 'System',
    [switch]$Offline,
    [switch]$NoInstall,
    [switch]$SkipOfficial
)
$ErrorActionPreference = 'Stop'
$expectedCatalog = '__CATALOG_SHA256__'
$catalogPath = Join-Path $PSScriptRoot 'distribution.json'
$baseUrl = 'https://github.com/SOMEBODYJUN/co-work-anl/releases/download/personal-proxy-v3.3.0/'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

function Test-Asset {
    param([string]$Path, $Entry)
    return ([IO.File]::Exists($Path) -and (Get-Item -LiteralPath $Path).Length -eq [long]$Entry.bytes -and
        (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash -eq $Entry.sha256)
}

function Move-VerifiedAsset {
    param([string]$Part, [string]$Target)
    if ([IO.File]::Exists($Target)) {
        # PowerShell 5.1 binds a null string as an empty backup filename.
        # Use an explicit sibling during the atomic replacement, then remove it.
        $backup = $Target + '.' + [guid]::NewGuid().ToString('N') + '.tmp'
        [IO.File]::Replace($Part, $Target, $backup)
        [IO.File]::Delete($backup)
    }
    else { [IO.File]::Move($Part, $Target) }
}

function Get-ReleaseAsset {
    param($Entry)
    $target = Join-Path $PayloadDir $Entry.file
    if (Test-Asset -Path $target -Entry $Entry) {
        Write-Host ('已校验  ' + $Entry.file)
        return
    }
    if ($Offline) { throw ('离线资源缺失或校验不符：' + $Entry.file) }
    $part = $target + '.part'
    $url = $baseUrl + [Uri]::EscapeDataString($Entry.file)
    for ($attempt = 1; $attempt -le 6; $attempt++) {
        $response = $null
        $inputStream = $null
        $outputStream = $null
        try {
            $offset = 0L
            if ([IO.File]::Exists($part)) { $offset = (Get-Item -LiteralPath $part).Length }
            if ($offset -eq [long]$Entry.bytes) {
                if (Test-Asset -Path $part -Entry $Entry) {
                    Move-VerifiedAsset -Part $part -Target $target
                    return
                }
                [IO.File]::Delete($part)
                $offset = 0L
            }
            if ($offset -gt [long]$Entry.bytes) {
                [IO.File]::Delete($part)
                $offset = 0L
            }
            $request = [Net.HttpWebRequest]::Create($url)
            $request.Method = 'GET'
            $request.UserAgent = 'PersonalProxy/3.3'
            $request.Timeout = 30000
            $request.ReadWriteTimeout = 60000
            $request.AllowAutoRedirect = $true
            if ($NetworkRoute -eq 'Direct') { $request.Proxy = $null }
            if ($offset -gt 0) { $request.AddRange($offset) }
            $response = $request.GetResponse()
            $status = [int]$response.StatusCode
            if ($status -eq 206) {
                $range = $response.Headers['Content-Range']
                if ($range -notmatch '^bytes (\d+)-(\d+)/(\d+)$' -or
                    [long]$Matches[1] -ne $offset -or [long]$Matches[3] -ne [long]$Entry.bytes) {
                    throw '下载服务器返回了不一致的字节范围。'
                }
            } elseif ($status -eq 200) {
                # A proxy that ignores Range gets a fresh write, never an append.
                $offset = 0L
            } else { throw '下载服务器没有提供可用文件。' }
            if ($response.ContentLength -gt 0 -and
                $response.ContentLength -ne ([long]$Entry.bytes - $offset)) {
                throw '下载长度与固定发行清单不一致。'
            }
            $mode = [IO.FileMode]::Create
            if ($offset -gt 0) { $mode = [IO.FileMode]::Append }
            $outputStream = [IO.File]::Open($part, $mode, [IO.FileAccess]::Write, [IO.FileShare]::Read)
            $inputStream = $response.GetResponseStream()
            $buffer = New-Object byte[] 1048576
            $received = $offset
            $watch = [Diagnostics.Stopwatch]::StartNew()
            Write-Host ('正在下载 {0}，从 {1:N1} / {2:N1} MiB 接续' -f $Entry.file, ($offset / 1MB), ($Entry.bytes / 1MB))
            while (($length = $inputStream.Read($buffer, 0, $buffer.Length)) -gt 0) {
                if (($received + $length) -gt [long]$Entry.bytes) { throw '下载超出锁定长度。' }
                $outputStream.Write($buffer, 0, $length)
                $received += $length
                if ($watch.ElapsedMilliseconds -gt 1000) {
                    Write-Progress -Activity $Entry.file -Status ('{0:N1} / {1:N1} MiB' -f ($received / 1MB), ($Entry.bytes / 1MB)) `
                        -PercentComplete ([int](100 * $received / [long]$Entry.bytes))
                    $watch.Restart()
                }
            }
            $outputStream.Flush($true)
            $outputStream.Dispose()
            $outputStream = $null
            if (!(Test-Asset -Path $part -Entry $Entry)) {
                if ($received -ge [long]$Entry.bytes) { [IO.File]::Delete($part) }
                throw '资源尚未完整通过 SHA-256 校验。'
            }
            Move-VerifiedAsset -Part $part -Target $target
            Write-Host ('已校验  ' + $Entry.file)
            return
        } catch {
            if ($attempt -eq 6) {
                throw ('未取得完整资源：{0}。已保留可接续分片；网络恢复后运行同一入口。' -f $Entry.file)
            }
            Write-Host ('{0} 第 {1} 次传输未完成，准备接续。' -f $Entry.file, $attempt)
        } finally {
            if ($outputStream) { $outputStream.Dispose() }
            if ($inputStream) { $inputStream.Dispose() }
            if ($response) { $response.Dispose() }
            Write-Progress -Activity $Entry.file -Completed
        }
        Start-Sleep -Seconds ([Math]::Min(8, $attempt * 2))
    }
}

$stage = $null
$downloadLock = $null
$exitCode = 1
try {
    if ($PSVersionTable.PSVersion.Major -lt 5) { throw '需要 Windows PowerShell 5.1 或更新版本。' }
    if (![IO.File]::Exists($catalogPath) -or
        (Get-FileHash -LiteralPath $catalogPath -Algorithm SHA256).Hash -ne $expectedCatalog) {
        throw '发行清单缺失或被修改。请从同一正式发行下载并完整解压 Start.zip。'
    }
    $catalog = [IO.File]::ReadAllText($catalogPath) | ConvertFrom-Json
    if ($catalog.schema -ne 1 -or $catalog.repository -ne 'SOMEBODYJUN/co-work-anl' -or
        $catalog.tag -ne 'personal-proxy-v3.3.0' -or $catalog.files.Count -lt 10) { throw '发行清单格式不符。' }
    $names = @{}
    foreach ($entry in $catalog.files) {
        if ($entry.file -notmatch '^[A-Za-z0-9][A-Za-z0-9_.+\-]{0,150}$' -or $entry.file.EndsWith('.') -or
            $entry.sha256 -notmatch '^[0-9a-f]{64}$' -or [long]$entry.bytes -le 0 -or
            [long]$entry.bytes -ge 500000000 -or $names.ContainsKey($entry.file)) { throw '发行文件条目无效。' }
        $names[$entry.file] = $true
    }
    if (!$names.ContainsKey($catalog.core)) { throw '发行缺少核心归档。' }
    if (![IO.Path]::IsPathRooted($PayloadDir)) { throw 'PayloadDir 必须是本机绝对路径。' }
    $PayloadDir = [IO.Path]::GetFullPath($PayloadDir)
    [void][IO.Directory]::CreateDirectory($PayloadDir)
    if ((Get-Item -LiteralPath $PayloadDir -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw '请选择本机普通资源目录，不使用链接或目录联接。'
    }
    try {
        $downloadLock = [IO.File]::Open((Join-Path $PayloadDir '.personal-proxy.lock'),
            [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
    } catch { throw '同一个资源目录已有下载或装配在进行，请先查看已打开的窗口。' }
    if (!$NoInstall -and ($env:OS -ne 'Windows_NT' -or ![Environment]::Is64BitProcess)) {
        throw '装配请使用原生 Windows x64 PowerShell，勿在 Linux/豆包沙箱中执行安装。'
    }
    $total = ($catalog.files | Measure-Object -Property bytes -Sum).Sum
    Write-Host ('Personal Proxy 3.3：{0} 件锁定资源，总计 {1:N2} GiB。已有正确资源会直接复用。' -f $catalog.files.Count, ($total / 1GB))
    Write-Host ('资源目录：' + $PayloadDir)
    foreach ($entry in $catalog.files) { Get-ReleaseAsset -Entry $entry }
    if ($NoInstall) {
        Write-Host '所有发行资源校验完成。再次运行同一入口即可装配。'
        $exitCode = 0
    } else {
        Add-Type -AssemblyName System.IO.Compression.FileSystem
        $stage = Join-Path $PayloadDir ('.assembly-' + [Guid]::NewGuid().ToString('N'))
        [void][IO.Directory]::CreateDirectory($stage)
        $archive = [IO.Compression.ZipFile]::OpenRead((Join-Path $PayloadDir $catalog.core))
        try {
            $seen = @{}
            $expanded = 0L
            foreach ($item in $archive.Entries) {
                $path = [IO.Path]::GetFullPath((Join-Path $stage $item.FullName))
                $mode = ($item.ExternalAttributes -shr 16) -band 0xF000
                if (!$path.StartsWith($stage + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase) -or
                    $mode -eq 0xA000 -or $seen.ContainsKey($path)) { throw '核心归档含无效路径。' }
                $seen[$path] = $true
                $expanded += $item.Length
            }
            if ($expanded -gt 300MB) { throw '核心归档大小不符。' }
        } finally { $archive.Dispose() }
        [IO.Compression.ZipFile]::ExtractToDirectory((Join-Path $PayloadDir $catalog.core), $stage)
        $entryPoint = Join-Path $stage 'bootstrap_local.ps1'
        if (![IO.File]::Exists($entryPoint)) { throw '核心归档没有装配入口。' }
        $params = @{PayloadDir=$PayloadDir; InstallRoot=$InstallRoot; PackagesDir=$PackagesDir;
            SkillsRoot=$SkillsRoot; PersonalRoot=$PersonalRoot; NetworkRoute=$NetworkRoute;
            Offline=[bool]$Offline; SkipOfficial=[bool]$SkipOfficial}
        if ($ConfigRoot) { $params.ConfigRoot = $ConfigRoot }
        & $entryPoint @params
        $exitCode = $LASTEXITCODE
        if ($null -eq $exitCode) { $exitCode = 1 }
    }
} catch {
    Write-Host ('未完成：' + $_.Exception.Message) -ForegroundColor Red
    $exitCode = 1
} finally {
    if ($stage -and [IO.Directory]::Exists($stage)) { Remove-Item -LiteralPath $stage -Recurse -Force }
    if ($downloadLock) { $downloadLock.Dispose() }
}
exit $exitCode
