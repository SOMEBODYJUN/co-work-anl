#Requires -Version 5.1
# Run beside the extracted CI installer, or from this repository with -Build.
[CmdletBinding()]
param(
    [switch]$Build,
    [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT' -or -not [Environment]::Is64BitProcess) {
    throw '请在 Windows x64 上使用 64 位 PowerShell。'
}

$name = '菠萝之王'
$oldName = '圆头耄耋'
$version = '0.4.0'
# Since 0.2.0 closing the world returns to the pet. The running app must
# acknowledge --quit-for-update and flush the last save before taking a snapshot.
$worldVersions = @('0.2.0', '0.3.0', $version)
$binary = 'maodie-desktop-pet.exe'
$registry = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall'
$oldFolder = Join-Path $env:LOCALAPPDATA $oldName
$newFolder = Join-Path $env:LOCALAPPDATA $name
$oldExe = Join-Path $oldFolder $binary
$newExe = Join-Path $newFolder $binary
$settings = Join-Path $env:APPDATA 'com.maodie.personal-proxy'

function Get-PetProcesses {
    Get-Process -Name 'maodie-desktop-pet' -ErrorAction SilentlyContinue
}

function Assert-PetInstallPath($Directory) {
    foreach ($path in @($Directory, (Join-Path $Directory $binary), (Join-Path $Directory 'uninstall.exe'))) {
        if (Test-Path -LiteralPath $path) {
            $item = Get-Item -Force -LiteralPath $path
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint -or
                $item.PSIsContainer -ne ($path -eq $Directory)) {
                throw "安装路径是链接或文件类型不符，停止更新 $path"
            }
        }
    }
}

function Get-PetRegistration($Product) {
    $key = Join-Path $registry $Product
    if (Test-Path -LiteralPath $key) {
        $entry = Get-ItemProperty -LiteralPath $key
        $location = Join-Path $env:LOCALAPPDATA $Product
        if ($entry.DisplayName -ne $Product -or
            ([string]$entry.InstallLocation).Trim('"') -ne $location -or
            ([string]$entry.UninstallString).Trim('"') -ne (Join-Path $location 'uninstall.exe')) {
            throw "卸载记录不符合预期，保留现状，请检查 $key"
        }
        return $entry
    }
}

function Invoke-PetInstaller($Executable) {
    $process = Start-Process -FilePath $Executable -ArgumentList '/S' -Wait -PassThru
    if ($process.ExitCode -ne 0) { throw "$Executable 退出码 $($process.ExitCode)" }
}

if ($Build) {
    if ($PSScriptRoot -match '^D:\\(Tools|Projects\\co-work-anl)(\\|$)') {
        throw '请将本分支解压到新的工作目录，再从那里构建。'
    }
    $adapter = Join-Path (Split-Path $PSScriptRoot -Parent) 'integrations\prepare.py'
    if (-not (Test-Path -LiteralPath $adapter -PathType Leaf)) { throw '本地构建需要本分支完整源码。' }
    $root = 'D:\maodie-dog-build'
    $createdRoot = -not (Test-Path -LiteralPath $root)
    if ($createdRoot) { New-Item -ItemType Directory -Path $root | Out-Null }
    if ((Get-Item -LiteralPath $root).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw '构建目录不能是链接。'
    }
    $dest = Join-Path $root ([IO.Path]::GetRandomFileName())
    New-Item -ItemType Directory -Path $dest | Out-Null
    Write-Host "本次独立构建目录 $dest"
    & $Python -I -X utf8 $adapter maodie --dest $dest --build native
    if ($LASTEXITCODE -ne 0) { throw "构建中止，保留 $dest 供排查。旧版未改动。" }
    $bundle = Join-Path $dest 'maodie\src-tauri\target\release\bundle\nsis'
} else {
    $bundle = $PSScriptRoot
}

$packages = @(Get-ChildItem -LiteralPath $bundle -File -Filter '*-setup.exe')
if ($packages.Count -ne 1) { throw "请在 $bundle 中保留唯一的 NSIS 安装包。" }
$setup = $packages[0]
if ($setup.VersionInfo.ProductName -ne $name -or $setup.VersionInfo.ProductVersion -ne $version) {
    throw '安装包产品名或版本不符。'
}
$hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $setup.FullName).Hash
if (-not $Build -and $hash -ne (Get-Content -Raw -LiteralPath (Join-Path $bundle 'installer.sha256')).Trim()) {
    throw '安装包 SHA-256 不符。'
}
Write-Host "$name $version   SHA-256 $hash"

Assert-PetInstallPath $oldFolder
Assert-PetInstallPath $newFolder
$old = Get-PetRegistration $oldName
$current = Get-PetRegistration $name
$uninstaller = Join-Path $oldFolder 'uninstall.exe'
if ($old -and ($old.DisplayVersion -ne '0.1.1' -or
    -not (Test-Path -LiteralPath $oldExe -PathType Leaf) -or
    -not (Test-Path -LiteralPath $uninstaller -PathType Leaf))) {
    throw '旧版版本号或卸载程序不符合预期。'
}
if ((-not $old -and (Test-Path -LiteralPath $oldExe)) -or
    (-not $current -and (Test-Path -LiteralPath $newExe)) -or
    ($current -and ($current.DisplayVersion -notin (@('0.1.2', '0.1.3', '0.1.4', '0.1.5') + $worldVersions) -or
        -not (Test-Path -LiteralPath $newExe -PathType Leaf) -or
        -not (Test-Path -LiteralPath (Join-Path $newFolder 'uninstall.exe') -PathType Leaf)))) {
    throw '发现未登记的桌宠或其他版本，保留现状。'
}

$running = @(Get-PetProcesses)
foreach ($pet in $running) {
    if ($pet.Path -notin @($oldExe, $newExe)) { throw '发现其他目录中的同名进程。请先正常退出。' }
}
$newRunning = @($running | Where-Object { $_.Path -eq $newExe })
$worldExit = $newRunning.Count -and $current -and $current.DisplayVersion -in $worldVersions
if ($worldExit) {
    $shutdown = Start-Process -FilePath $newExe -ArgumentList '--quit-for-update' -PassThru
    if (-not $shutdown.WaitForExit(15000) -or $shutdown.ExitCode -ne 0) {
        throw '新版桌宠未接受正常退出请求，未开始安装。请从托盘选择“退出”后重试。'
    }
}
foreach ($pet in $running) {
    if ((-not $pet.HasExited) -and ($pet.Path -ne $newExe -or -not $worldExit)) {
        [void]$pet.CloseMainWindow()
    }
}
if ($running.Count) {
    Write-Host '如托盘图标仍在，请在其菜单中选择“退出”。等待 60 秒，不会强杀。'
    for ($i = 0; $i -lt 60 -and (Get-PetProcesses); $i++) { Start-Sleep -Seconds 1 }
    if (Get-PetProcesses) { throw '桌宠仍在运行，未开始安装。' }
}

# The old and new NSIS product names have different uninstall keys. Never request app-data removal.
# Keep the whole roaming configuration in memory, outside the build and the CI artifacts.
$folders = [Collections.Generic.List[string]]::new()
$snapshot = @{}
function Save-PetConfig($Directory) {
    if ((Get-Item -Force -LiteralPath $Directory).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "配置目录是链接，停止更新 $Directory"
    }
    $folders.Add($Directory)
    foreach ($item in Get-ChildItem -Force -LiteralPath $Directory) {
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw '配置中存在链接，停止更新。' }
        if ($item.PSIsContainer) {
            Save-PetConfig $item.FullName
        } else {
            $snapshot[$item.FullName] = [IO.File]::ReadAllBytes($item.FullName)
        }
    }
}
function Restore-PetConfig {
    foreach ($dir in $folders) {
        if ([IO.Directory]::CreateDirectory($dir).Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw '安装中配置目录变为链接，停止恢复。'
        }
    }
    $conflicts = 0
    foreach ($path in $snapshot.Keys) {
        $data = $snapshot[$path]
        if (-not (Test-Path -LiteralPath $path)) {
            # CreateNew never overwrites a competing writer.
            $out = [IO.File]::Open($path, [IO.FileMode]::CreateNew)
            try { $out.Write($data, 0, $data.Length) } finally { $out.Dispose() }
        }
        if ((Get-Item -Force -LiteralPath $path).Attributes -band [IO.FileAttributes]::ReparsePoint -or
            [Collections.StructuralComparisons]::StructuralEqualityComparer.Equals($data, [IO.File]::ReadAllBytes($path)) -eq $false) {
            $conflicts++
        }
    }
    if ($conflicts) { throw "检测到 $conflicts 个配置文件有并发改动，保留当前内容，未启动桌宠。" }
    Write-Host "已核对原配置目录，$($snapshot.Count) 个文件。"
}
if (Test-Path -LiteralPath $settings) {
    if (-not (Test-Path -LiteralPath $settings -PathType Container)) { throw "配置目录无效 $settings" }
    Save-PetConfig $settings
}
try {
    if ($old) {
        Invoke-PetInstaller $uninstaller
        if ((Get-PetRegistration $oldName) -or (Test-Path -LiteralPath $oldExe)) {
            throw '旧版未完全退出或卸载，停止以免重复安装。'
        }
    }
    Invoke-PetInstaller $setup.FullName
} catch {
    Write-Warning "安装未完成，正在核对并恢复缺失配置。安装包保留在 $($setup.FullName)。若旧版已卸载，处理报错后可重新运行此安装包。"
    throw
} finally {
    Restore-PetConfig
}
Assert-PetInstallPath $newFolder
$installed = Get-PetRegistration $name
if ($installed.DisplayVersion -ne $version -or (Get-PetRegistration $oldName) -or
    (Test-Path -LiteralPath $oldExe) -or -not (Test-Path -LiteralPath $newExe -PathType Leaf) -or
    -not (Test-Path -LiteralPath (Join-Path $newFolder 'uninstall.exe') -PathType Leaf)) {
    throw '安装后进程文件或卸载项检查失败。'
}
if (-not (Get-PetProcesses)) { Start-Process -FilePath $newExe }
Start-Sleep -Seconds 5
$active = @(Get-PetProcesses)
if ($active.Count -ne 1 -or $active[0].Path -ne $newExe) { throw '桌宠未成功启动或有重复进程。' }
Write-Host "已核对新版安装、卸载项及单个运行进程，PID $($active[0].Id)。"
Write-Host '请从聊天页或托盘打开“小屋与散步”。WASD 移动主人，M 查看地点，轻按空格互动，长按选择动作，Q 招呼，F 近身扣解，Shift 收绳。Esc 暂停、回访经典小世界或保存回桌面。'
if ($Build) {
    $answer = Read-Host "全部验收通过后输入 OK 清理本次构建目录，其他输入保留 $dest"
    if ($answer -ceq 'OK') {
        foreach ($directory in @($root, $dest)) {
            if ((Get-Item -Force -LiteralPath $directory).Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "构建目录已变成链接，停止清理 $directory"
            }
        }
        # Windows Git objects can be read-only. Never chmod pnpm links or their targets.
        $cleanup = @'
import os, shutil, stat, sys
def retry_readonly(remove, path, error):
    info = os.lstat(path)
    if not (isinstance(error[1], PermissionError) and stat.S_ISREG(info.st_mode)
            and info.st_nlink == 1 and not info.st_mode & stat.S_IWRITE):
        raise error[1]
    os.chmod(path, stat.S_IWRITE)
    remove(path)
shutil.rmtree(sys.argv[1], onerror=retry_readonly)
'@
        & $Python -I -X utf8 -c $cleanup $dest
        if ($LASTEXITCODE -ne 0) { throw "未能清理 $dest" }
        if ($createdRoot -and -not (Get-ChildItem -Force -LiteralPath $root)) {
            [IO.Directory]::Delete($root, $false)
        }
        Write-Host "已清理本次构建目录 $dest"
    }
}
