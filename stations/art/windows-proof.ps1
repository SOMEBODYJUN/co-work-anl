# CI-only desktop check. Never drives a user's browser or opens an account.
$ErrorActionPreference='Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') { throw 'Hosted CI only' }
$work=(Resolve-Path verify).Path
$tools=Join-Path $work '独立 工具'
$projects=Join-Path $work '创作 作品'
$art=Join-Path $PSScriptRoot 'art.py'
$base=@('--packages',$tools,'--projects',$projects)
$exe=python -I -X utf8 $art location @base
if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $exe)) { throw 'Shotcut location' }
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
  [DllImport("user32.dll")] public static extern IntPtr GetLastActivePopup(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsWindowEnabled(IntPtr h);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
  [StructLayout(LayoutKind.Sequential)] public struct Box {public int x, y, right, bottom;}
}
'@
for ($i=0; $i -lt 90; $i++) {
    Start-Sleep -Seconds 1
    $p=Get-Process -Name shotcut -ErrorAction SilentlyContinue | Where-Object {
        $_.Path -eq $exe -and $_.MainWindowHandle -ne 0 -and $_.MainWindowTitle -match 'cut\.mlt'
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
Write-Host $p.MainWindowTitle
$window=$p.MainWindowHandle
$modified=$p.MainWindowTitle.Contains('*')
$cut=Join-Path $projects '白礁港\cuts\r002\cut.mlt'
$before=(Get-FileHash -LiteralPath $cut).Hash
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
if (-not (Test-Path -LiteralPath (Join-Path $work 'native.png'))) { throw 'No native screenshot' }
python -I -X utf8 $art stop @base
if ($LASTEXITCODE -ne 0) { throw 'Stop' }
# Only in this hosted runner's synthetic film. Shotcut can mark a freshly imported
# MLT as modified. Its continueModified() dialog defaults to Yes (save).
if ($modified -and -not $p.WaitForExit(1000)) {
    $dialog=[NativeCapture]::GetLastActivePopup($window)
    [uint32]$owner=0
    [void][NativeCapture]::GetWindowThreadProcessId($dialog,[ref]$owner)
    if ($owner -ne $p.Id -or $window -eq $dialog -or [NativeCapture]::IsWindowEnabled($window)) {
        throw 'Expected a modal save dialog owned by the synthetic project'
    }
    Write-Host 'Confirming native Save in hosted test project'
    [void][NativeCapture]::PostMessage($dialog,0x100,[IntPtr]13,[IntPtr]1)
    [void][NativeCapture]::PostMessage($dialog,0x101,[IntPtr]13,[IntPtr](-1073741823))
}
if (-not $p.WaitForExit(20000)) { throw 'Window still open, check a native dialog' }
if ($modified) {
    if ($before -eq (Get-FileHash -LiteralPath $cut).Hash) { throw 'Edits were not saved' }
    python -I -X utf8 $art render @base --project (Join-Path $projects '白礁港') --no-open
    if ($LASTEXITCODE -ne 0) { throw 'Render from the natively saved timeline' }
}
