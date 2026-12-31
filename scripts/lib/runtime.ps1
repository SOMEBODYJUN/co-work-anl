# Shared launch helpers. UTF-8 BOM for Windows PowerShell 5.1.
function ConvertTo-NativeArgument([string]$Value) {
    if ($Value -match '[\r\n\x00]') { throw 'Invalid command argument.' }
    $escaped = [regex]::Replace($Value, '(\\*)"', '$1$1\"')
    return '"' + [regex]::Replace($escaped, '(\\+)$', '$1$1') + '"'
}

function Write-LocalJson([string]$Path, $Value) {
    $temporary = $Path + '.' + [guid]::NewGuid().ToString('N') + '.tmp'
    try {
        $text = ConvertTo-Json -InputObject $Value -Depth 20
        [IO.File]::WriteAllText($temporary, $text, (New-Object Text.UTF8Encoding($false)))
        if ([IO.File]::Exists($Path)) {
            # File.Replace is atomic on NTFS. An explicit empty string is not a
            # valid backup name on .NET Framework. Use a short-lived sibling.
            $backup = $temporary + '.old'
            [IO.File]::Replace($temporary, $Path, $backup)
            [IO.File]::Delete($backup)
        } else { [IO.File]::Move($temporary, $Path) }
    } finally {
        [IO.File]::Delete($temporary)
    }
}

function Get-WorkstationState {
    $path = Join-Path $env:LOCALAPPDATA 'PersonalProxy\install.json'
    if (-not [IO.File]::Exists($path)) { throw '请先运行 bootstrap_local.ps1 完成本机装配。' }
    $state = [IO.File]::ReadAllText($path) | ConvertFrom-Json
    if ($state.schema -ne 1) { throw '不兼容的本机装配状态。' }
    foreach ($key in @('Root','Python','Packages','Payloads','Personal')) {
        if ($state.paths.$key -notmatch '^[A-Za-z]:[\\/]') { throw "安装路径无效：$key" }
    }
    if (-not [IO.File]::Exists($state.paths.Python)) { throw '宿主 Python 已移动，请重新运行装配。' }
    return $state
}

function Get-LaunchEnvironment {
    $before = @{}
    foreach ($key in @('PP_DOCKER_EXE','PP_DOCKER_DESKTOP','PYTHONUTF8','PYTHONNOUSERSITE',
                         'PYTHONDONTWRITEBYTECODE','NODE_OPTIONS','NODE_PATH','PATH')) {
        $before[$key] = [Environment]::GetEnvironmentVariable($key, 'Process')
    }
    return $before
}
function Restore-LaunchEnvironment($Before) {
    foreach ($key in $Before.Keys) {
        [Environment]::SetEnvironmentVariable($key, $Before[$key], 'Process')
    }
}
function Set-WorkstationProcessEnvironment($Paths) {
    # Only the launcher process and its children see these values.
    $env:PP_DOCKER_EXE = $Paths.DockerCli
    $env:PP_DOCKER_DESKTOP = $Paths.DockerDesktop
    $env:PYTHONUTF8 = '1'
    $env:PYTHONNOUSERSITE = '1'
    $env:PYTHONDONTWRITEBYTECODE = '1'
    $env:NODE_OPTIONS = $null
    $env:NODE_PATH = $null
    $bin = @((Join-Path $env:SystemRoot 'System32'))
    if ($Paths.Node) { $bin += (Split-Path $Paths.Node) }
    $office = Join-Path $Paths.Packages 'learning-33\officecli'
    if ([IO.File]::Exists((Join-Path $office 'officecli.exe'))) { $bin += $office }
    $env:PATH = ($bin -join ';') + ';' + $env:PATH
}

function Get-ViewProcess($State, [string]$ReadyFile) {
    $p = Get-Process -Id $State.ProcessId -ErrorAction SilentlyContinue
    if (-not $p -or $p.Path -ne $State.Executable -or
        $p.StartTime.ToUniversalTime().Ticks -ne [long]$State.StartTicks) { return }
    # Protect against a stale PID or unrelated Python process. Also match
    # the unique ready-file argument generated for this particular launch.
    $info = Get-CimInstance Win32_Process -Filter "ProcessId=$($p.Id)" -ErrorAction Stop
    if ($info.CommandLine -and $info.CommandLine.Contains($ReadyFile)) { return $p }
}

function Get-ViewAddress([string]$ReadyFile) {
    if (-not [IO.File]::Exists($ReadyFile)) { return }
    $address = ([IO.File]::ReadAllText($ReadyFile) | ConvertFrom-Json).url
    if ($address -cnotmatch '^http://127\.0\.0\.1:([1-9][0-9]{0,4})/(ocr|\?token=[A-Za-z0-9_-]+)$' -or
        [int]$Matches[1] -gt 65535) { throw '无法验证本机页面地址。' }
    # No proxy, redirects or auth cookie. The browser opens the actual URL.
    $tcp = New-Object Net.Sockets.TcpClient
    try {
        $pending = $tcp.BeginConnect('127.0.0.1', [int]$Matches[1], $null, $null)
        if (-not $pending.AsyncWaitHandle.WaitOne(500)) { return }
        $tcp.EndConnect($pending)
        return $address
    } catch [Net.Sockets.SocketException] { return }
    finally { $tcp.Dispose() }
}

function Close-ViewProcess($Process) {
    # Pin the original handle, never kill by image name or by port.
    if ($Process -and -not $Process.HasExited) {
        $Process.Kill()
        if (-not $Process.WaitForExit(5000)) { throw '本机页面未停止，请稍后重试。' }
    }
}

function Invoke-LocalView {
    param(
        [ValidateSet('ocr','pygwalker')][string]$Id, [string]$Action, $Paths,
        [string]$Source, [switch]$Headless
    )
    $folder = Join-Path $env:LOCALAPPDATA 'PersonalProxy\services'
    [void][IO.Directory]::CreateDirectory($folder)
    $file = Join-Path $folder "$Id.json"
    # Serialize clicks from Start and HarnessKit. A process crash releases the lock.
    $deadline = [DateTime]::UtcNow.AddSeconds(95)
    $lock = $null
    while (-not $lock) {
        try { $lock = [IO.File]::Open("$file.lock",'OpenOrCreate','ReadWrite','None') }
        catch [IO.IOException] {
            if ([DateTime]::UtcNow -ge $deadline) { throw '另一启动操作尚未结束。' }
            Start-Sleep -Milliseconds 250
        }
    }
    try {
        if ([IO.File]::Exists($file)) {
            $state = [IO.File]::ReadAllText($file) | ConvertFrom-Json
            if ($state.Nonce -notmatch '^[a-f0-9]{32}$') { throw '本机页面记录无效。' }
            $ready = Join-Path $folder "$Id-$($state.Nonce).ready"
            $process = Get-ViewProcess $state $ready
            if ($process -and $Action -eq 'open') {
                if ($Source -ne [string]$state.Source) { throw '请先停止当前数据页面，再换文件。' }
                $address = Get-ViewAddress $ready
                if ($address) {
                    if (-not $Headless) {
                        try { [void][Diagnostics.Process]::Start($address) }
                        catch { throw '无法打开默认浏览器，请核对 Windows 默认应用。' }
                    }
                    return
                }
            }
            Close-ViewProcess $process
            [IO.File]::Delete($ready)
            [IO.File]::Delete($file)
        }
        if ($Action -eq 'stop') { return }
        $nonce = [guid]::NewGuid().ToString('N')
        $ready = Join-Path $folder "$Id-$nonce.ready"
        $learning = Join-Path $Paths.Packages 'learning-33'
        $exe = $Paths.Python
        if ($Id -eq 'ocr') {
            $parameters = @((Join-Path $Paths.Root 'stations\ocr\texo.py'), '--dir', (Join-Path $learning 'ocr'))
        } else {
            $exe = Join-Path $learning 'data-env\Scripts\python.exe'
            $parameters = @((Join-Path $Paths.Root 'stations\data\explore.py'), '--home', (Join-Path $Paths.Personal 'Study'))
            if ($Source) { $parameters += $Source }
        }
        $parameters = @('-I','-B','-X','utf8') + $parameters + @('--ready-file',$ready)
        $start = New-Object Diagnostics.ProcessStartInfo
        $start.FileName = $exe
        $start.WorkingDirectory = $folder
        $start.UseShellExecute = $false
        $start.CreateNoWindow = $true
        $start.Arguments = ($parameters | ForEach-Object { ConvertTo-NativeArgument $_ }) -join ' '
        $parent = [Diagnostics.Process]::Start($start)
        $worker = $parent
        try {
            $deadline = [DateTime]::UtcNow.AddSeconds(90)
            do {
                if ($parent.HasExited) { throw "本机页面启动失败，进程退出码 $($parent.ExitCode)。请核对资源或数据文件。" }
                $address = Get-ViewAddress $ready
                if ($address) { break }
                Start-Sleep -Milliseconds 150
            } while ([DateTime]::UtcNow -lt $deadline)
            # Windows venv launchers can remain as a redirector while a child
            # base interpreter owns the TCP server. Identify the real worker.
            if ($Id -eq 'pygwalker') {
                $children = @(Get-CimInstance Win32_Process -Filter "ParentProcessId=$($parent.Id)" |
                    Where-Object { $_.CommandLine -and $_.CommandLine.Contains($ready) -and
                        $_.ExecutablePath -in @($Paths.Python,$exe) })
                if ($children.Count -eq 1) { $worker = Get-Process -Id $children[0].ProcessId }
            }
            if (-not $address) { throw '本机页面启动超时。' }
            $state = [ordered]@{
                ProcessId=$worker.Id; StartTicks=[string]$worker.StartTime.ToUniversalTime().Ticks
                Executable=$worker.Path; Nonce=$nonce; Source=$Source
            }
            if (-not (Get-ViewProcess $state $ready)) { throw '无法核对页面进程身份。' }
            Write-LocalJson $file $state
        } catch {
            Close-ViewProcess $worker
            [IO.File]::Delete($ready)
            throw
        }
        if (-not $Headless) {
            try { [void][Diagnostics.Process]::Start($address) }
            catch { throw '无法打开默认浏览器，请核对 Windows 默认应用。' }
        }
    } finally { $lock.Dispose() }
}

function Initialize-UnicodeShellLink {
    # Do not route either the .lnk name or its target through the legacy ANSI
    # WSH wrapper. Windows Shell and IPersistFile both accept UTF-16 directly.
    if ('PersonalProxy.WindowsLink' -as [type]) { return }
    Add-Type -TypeDefinition @'
using System;
using System.IO;
using System.Text;
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.ComTypes;

namespace PersonalProxy {
    [ComImport, Guid("00021401-0000-0000-C000-000000000046")]
    internal class ShellLink {}

    [ComImport, InterfaceType(ComInterfaceType.InterfaceIsIUnknown),
     Guid("000214F9-0000-0000-C000-000000000046")]
    internal interface IShellLinkW {
        void GetPath([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int count, IntPtr findData, uint flags);
        void GetIDList(out IntPtr pidl);
        void SetIDList(IntPtr pidl);
        void GetDescription([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int count);
        void SetDescription([MarshalAs(UnmanagedType.LPWStr)] string text);
        void GetWorkingDirectory([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int count);
        void SetWorkingDirectory([MarshalAs(UnmanagedType.LPWStr)] string path);
        void GetArguments([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int count);
        void SetArguments([MarshalAs(UnmanagedType.LPWStr)] string text);
        void GetHotkey(out ushort key);
        void SetHotkey(ushort key);
        void GetShowCmd(out int cmd);
        void SetShowCmd(int cmd);
        void GetIconLocation([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder text, int count, out int index);
        void SetIconLocation([MarshalAs(UnmanagedType.LPWStr)] string path, int index);
        void SetRelativePath([MarshalAs(UnmanagedType.LPWStr)] string path, uint reserved);
        void Resolve(IntPtr window, uint flags);
        void SetPath([MarshalAs(UnmanagedType.LPWStr)] string path);
    }

    public sealed class WindowsLink {
        public string TargetPath, Arguments, WorkingDirectory, Description, IconLocation;
        public static WindowsLink Read(string file) {
            var shell = (IShellLinkW)new ShellLink();
            try {
                ((IPersistFile)shell).Load(file, 0);
                var buffer = new StringBuilder(32768);
                var result = new WindowsLink();
                shell.GetPath(buffer, buffer.Capacity, IntPtr.Zero, 0);
                result.TargetPath = buffer.ToString();
                shell.GetDescription(buffer.Clear(), buffer.Capacity);
                result.Description = buffer.ToString();
                shell.GetArguments(buffer.Clear(), buffer.Capacity);
                result.Arguments = buffer.ToString();
                shell.GetWorkingDirectory(buffer.Clear(), buffer.Capacity);
                result.WorkingDirectory = buffer.ToString();
                int index;
                shell.GetIconLocation(buffer.Clear(), buffer.Capacity, out index);
                result.IconLocation = buffer.ToString();
                return result;
            } finally {
                Marshal.FinalReleaseComObject(shell);
            }
        }

        public static void Save(string file, string target, string arguments, string owner, string icon) {
            string workDir = Path.GetDirectoryName(target);
            string tmp = Path.Combine(Path.GetDirectoryName(file), Guid.NewGuid().ToString("N") + ".lnk");
            try {
                var shell = (IShellLinkW)new ShellLink();
                try {
                    shell.SetPath(target);
                    shell.SetDescription(owner);
                    shell.SetWorkingDirectory(workDir);
                    if (!String.IsNullOrEmpty(arguments)) shell.SetArguments(arguments);
                    if (!String.IsNullOrEmpty(icon)) shell.SetIconLocation(icon, 0);
                    ((IPersistFile)shell).Save(tmp, true);
                } finally {
                    Marshal.FinalReleaseComObject(shell);
                }
                var actual = Read(tmp);
                if (!String.Equals(actual.TargetPath, target, StringComparison.OrdinalIgnoreCase) ||
                    !String.Equals(actual.WorkingDirectory, workDir, StringComparison.OrdinalIgnoreCase) ||
                    actual.Arguments != arguments || actual.Description != owner)
                    throw new IOException("Windows Shell shortcut verification failed: " + file);
                if (File.Exists(file)) {
                    if (Read(file).Description != owner) throw new IOException("Existing shortcut preserved: " + file);
                    File.Replace(tmp, file, null);
                } else {
                    File.Move(tmp, file);
                }
            } finally {
                if (File.Exists(tmp)) File.Delete(tmp);
            }
        }
    }
}
'@
}
