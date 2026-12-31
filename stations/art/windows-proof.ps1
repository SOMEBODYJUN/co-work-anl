# CI-only desktop check. Never drives a user's browser or opens an account.
$ErrorActionPreference='Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') { throw 'Hosted CI only' }
$work=(Resolve-Path verify).Path
$tools=Join-Path $work '独立 工具'
$projects=Join-Path $work '创作 作品'
$art=Join-Path $PSScriptRoot 'art.py'
$spec=(Get-Content -Raw -Encoding UTF8 delivery/art.json | ConvertFrom-Json).files[0]
$exe=Join-Path $tools ("Art\Shotcut-"+$spec.version+"\shotcut.exe")
$base=@('--packages',$tools,'--projects',$projects)
python -I -X utf8 $art plan @base --no-open
if ($LASTEXITCODE -ne 0) { throw 'Planning' }
python -I -X utf8 $art new @base --no-open
if ($LASTEXITCODE -ne 0) { throw 'New project' }
python -I -X utf8 $art edit @base --project (Join-Path $projects '白礁港')
if ($LASTEXITCODE -ne 0) { throw 'Edit' }
Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public class NativeCapture {
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out Box r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint options);
  [StructLayout(LayoutKind.Sequential)] public struct Box {public int x, y, right, bottom;}
}
'@
for ($i=0; $i -lt 90; $i++) {
    Start-Sleep -Seconds 1
    $p=Get-Process -Name shotcut -ErrorAction SilentlyContinue | Where-Object {
        $_.Path -eq $exe -and $_.MainWindowHandle -ne 0 -and $_.MainWindowTitle -match 'cut(\.mlt)?'
    } | Select-Object -First 1
    if ($p) { break }
}
if (-not $p) {
    Get-Process -Name shotcut -ErrorAction SilentlyContinue | Select-Object Id, MainWindowTitle
    Get-Content -LiteralPath "$tools\Art\profile\shotcut-log.txt" -Tail 25 -ErrorAction SilentlyContinue
    throw 'No project window'
}
Write-Host $p.MainWindowTitle
Start-Sleep -Seconds 7
$p.Refresh()
if ($p.HasExited) { throw 'Editor exited during load' }
$r=New-Object NativeCapture+Box
if ([NativeCapture]::GetWindowRect($p.MainWindowHandle,[ref]$r) -and ($r.right-$r.x) -gt 0 -and ($r.bottom-$r.y) -gt 0) {
    $img=New-Object System.Drawing.Bitmap(($r.right-$r.x),($r.bottom-$r.y))
    $g=[Drawing.Graphics]::FromImage($img)
    $dc=$g.GetHdc()
    try { $ok=[NativeCapture]::PrintWindow($p.MainWindowHandle,$dc,2) }
    finally { $g.ReleaseHdc($dc); $g.Dispose() }
    if ($ok) { $img.Save((Join-Path $work 'native.png'),[Drawing.Imaging.ImageFormat]::Png) }
    $img.Dispose()
}
python -I -X utf8 $art stop @base
if ($LASTEXITCODE -ne 0) { throw 'Stop' }
if (-not $p.WaitForExit(20000)) { throw 'Window still open, check a native dialog' }
