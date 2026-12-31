# Run only in a disposable Windows VM, using the real host PowerShell 5.1.
param([string]$Base)
$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $PSVersionTable.PSVersion.Major -ne 5) { throw 'Requires a Windows PowerShell CI worker.' }
$hostShell = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
$homeDir = Join-Path $Base '中文 实验'
$assets = Join-Path $homeDir '发行 资源'
$root = Join-Path $homeDir '个人 工作站'
$pkg = Join-Path $homeDir '便携 软件'
$personal = Join-Path $homeDir '个人 资料'
$skills = Join-Path $homeDir '专业 方法'
$config = Join-Path $homeDir '原生 设置'
$menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Personal Proxy'
$stateDir = Join-Path $env:LOCALAPPDATA 'PersonalProxy'
if ([IO.Directory]::Exists($menu) -or [IO.Directory]::Exists($stateDir)) { throw 'Require a clean Windows account' }
[void][IO.Directory]::CreateDirectory($config)
[IO.Directory]::Move((Join-Path $Base 'assets'),$assets)
$sample = Join-Path $homeDir '原文 不改'
[void][IO.Directory]::CreateDirectory($sample)
$original = Join-Path $sample 'SKILL.md'
[IO.File]::WriteAllText($original,"---`nname: demonstration`ndescription: Only a CI fixture.`n---`n保留原文。")
$hash = (Get-FileHash -LiteralPath $original).Hash
[IO.File]::WriteAllText((Join-Path $config 'skills.json'),'{"keep":"个人配置","entries":[]}')
[IO.File]::WriteAllText((Join-Path $config 'mcp_config.json'),'{"keep":73,"mcpServers":{"personal":{"disabled":true}}}')
$starter = Join-Path $Base 'Starter\Get-Workstation.ps1'
$entry = Join-Path $root 'bootstrap_local.ps1'
$cmd = Join-Path $root 'pp.cmd'
$installed = Join-Path $stateDir 'install.json'
$inventory = Join-Path $stateDir 'launch.json'
$flags = @('-NoProfile','-ExecutionPolicy','Bypass','-File')
$roots = @('-PayloadDir',$assets,'-InstallRoot',$root,'-PackagesDir',$pkg,'-PersonalRoot',$personal,
    '-SkillsRoot',$skills,'-ConfigRoot',$config,'-SkipOfficial','-Offline')
function Read-Local([string]$File) { [IO.File]::ReadAllText($File) | ConvertFrom-Json }
function Test-Exit([string]$Label) { if ($LASTEXITCODE) { throw "$Label exit code $LASTEXITCODE" } }
function Test-App([string]$Id) {
    & $cmd -Id $Id -Action open -Headless
    Test-Exit "open $Id"
    $record = Join-Path $stateDir "services\$Id.json"
    $one = Read-Local $record
    & $cmd -Id $Id -Action open -Headless
    Test-Exit "second open $Id"
    $two = Read-Local $record
    if ($one.ProcessId -ne $two.ProcessId -or $one.StartTicks -ne $two.StartTicks) { throw "Service not reused $Id" }
    $file = Join-Path $stateDir "services\$Id-$($one.Nonce).ready"
    $url = (Read-Local $file).url
    try {
        $request = [Net.HttpWebRequest]::Create($url)
        $request.Proxy = $null
        $request.CookieContainer = New-Object Net.CookieContainer
        $request.Timeout = 45000
        $response = $request.GetResponse()
        try {
            $reader = New-Object IO.StreamReader($response.GetResponseStream())
            $body = $reader.ReadToEnd()
            if ($response.StatusCode -ne 200 -or $body.Length -lt 200) { throw 'Empty browser surface' }
        } finally { $response.Dispose() }
    } catch { throw "Native page response failed for $Id" }
    & $cmd -Id $Id -Action stop
    Test-Exit "stop $Id"
    if ((Get-Process -Id $one.ProcessId -ErrorAction SilentlyContinue) -or [IO.File]::Exists($file)) { throw "$Id still active" }
    Write-Host "$Id HTTP 200, repeat launch, ownership and shutdown verified."
}

$baseline = [Environment]::GetEnvironmentVariable('PATH','User')
& $hostShell @flags $starter @roots
Test-Exit 'Starter'
if (Get-ChildItem $assets -Directory -Filter '.assembly-*') { throw 'Source staging directory retained' }
# Prove first-run, recovery and all launchers are independent of the source.
[IO.Directory]::Delete((Split-Path $starter), $true)
$state = Read-Local $installed
if ($state.phase -ne 'complete' -or $state.paths.Root -ne $root -or $state.paths.Payloads -ne $assets) { throw 'Wrong roots' }
if (-not [IO.File]::Exists($state.paths.HarnessKit) -or -not $state.paths.WebView2) { throw 'Missing desktop' }
$python = $state.paths.Python
& $python -I -B -X utf8 (Join-Path $root 'scripts\professional.py') link --skills-root $skills --config-root $config --path $sample
Test-Exit 'Private method registration'
$gone = Join-Path $assets 'professional-methods.zip'
[IO.File]::Move($gone, "$gone.pending")
try {
    & $hostShell @flags $entry -SkipOfficial -Offline
    if ($LASTEXITCODE -ne 2) { throw 'Missing package should fail only one step' }
    $incomplete = Read-Local $installed
    $failed = @($incomplete.steps | Where-Object { $_.Status -eq 'FAILED' })
    if ($incomplete.phase -ne 'partial' -or $failed.Count -ne 1 -or $failed[0].Name -ne '专业方法') {
        throw 'Incorrect isolated failure'
    }
    if (-not (Read-Local $inventory).ocr) { throw 'Unrelated tool lost' }
} finally { [IO.File]::Move("$gone.pending", $gone) }
& $hostShell @flags $entry -SkipOfficial -Offline
Test-Exit 'Resume from installed copy'
$state = Read-Local $installed
if ($state.phase -ne 'complete' -or $state.paths.Root -ne $root -or $state.paths.Python -ne $python) { throw 'Resume changed runtime' }
$inv = Read-Local $inventory
foreach ($id in @('gopeed','syncclipboard','localsend','es','ripgrep','everything','rclone','scrcpy','bookkeeping','ocr','pygwalker',
    'officecli','pdf4qt','pandoc','art')) {
    if (-not [IO.File]::Exists($inv.$id.path) -or -not $inv.$id.version) { throw "Not registered $id" }
}
$methods = Read-Local (Join-Path $config 'skills.json')
if ($methods.keep -ne '个人配置' -or $methods.inherits.Count -ne 2 -or $methods.entries.Count -ne 2 -or
    $methods.entries.path -notcontains $sample -or $methods.entries.path -notcontains (Join-Path $pkg 'Bookkeeping')) { throw 'Native skill registration' }
if ((Get-FileHash -LiteralPath $original).Hash -ne $hash) { throw 'Private method changed' }
if ((Read-Local (Join-Path $config 'mcp_config.json')).keep -ne 73) { throw 'Overwrote user-defined MCP' }
if ((Read-Local (Join-Path $state.paths.SkillDock 'mcp_config.json')).mcpServers.dock.command -ne $state.paths.Node) { throw 'Wrong Node host' }
. (Join-Path $root 'scripts\lib\runtime.ps1')
Initialize-UnicodeShellLink
$launch = Join-Path $root 'scripts\launch.ps1'
$checks = @(
    @('HarnessKit 个人工作站',$state.paths.HarnessKit,''),
    @('Gopeed 下载',$inv.gopeed.path,''),
    @('scrcpy 手机投屏',$hostShell,'scrcpy'),
    @('Texo 公式识别',$hostShell,'ocr'),
    @('Bookkeeping 账本',$hostShell,'bookkeeping'),
    @('PyGWalker 数据探索',$hostShell,'pygwalker'),
    @('Shotcut 影视剪辑',$hostShell,'art'),
    @('中文使用手册',(Join-Path $root 'docs\handbook\index.html'),'')
)
foreach ($row in $checks) {
    $title, $target, $verb = $row
    $filename = Join-Path $menu "$title.lnk"
    if (-not [IO.File]::Exists($filename)) { throw "Missing .lnk file $title" }
    $shortcut = [PersonalProxy.WindowsLink]::Read($filename)
    $expected = if ($verb) { '-NoProfile -ExecutionPolicy Bypass -File "' + $launch + '" -Id ' + $verb + ' -Action open' } else { '' }
    if ($shortcut.TargetPath -ne $target -or $shortcut.Arguments -cne $expected -or
        $shortcut.Description -cne "Personal Proxy v3.3 | $title" -or $shortcut.WorkingDirectory -ne (Split-Path $target)) {
        throw "Broken Unicode shortcut $title"
    }
    if ($verb -eq 'art' -and ($shortcut.IconLocation -ne $state.paths.Shotcut -or -not [IO.File]::Exists($shortcut.IconLocation))) {
        throw 'Shotcut portable runtime was not resolved from the installed release'
    }
}
Write-Host 'Unicode Windows .lnk round trip verified for native apps, stations, handbook and phone.'
$mirrorVersion = & $inv.scrcpy.path --version
Test-Exit 'scrcpy version'
if (($mirrorVersion | Out-String) -notmatch 'scrcpy 5\.2') { throw 'scrcpy version mismatch' }
if ($baseline -ne [Environment]::GetEnvironmentVariable('PATH','User')) { throw 'Changed user PATH' }
foreach ($id in @('officecli','pandoc')) {
    $help = & $hostShell @flags (Join-Path $root 'scripts\launch.ps1') -Id $id -Action open
    Test-Exit "$id help"
    if (($help | Out-String).Length -lt 40) { throw "Empty $id output" }
}
# Let every independent native station report its own result in one run.
$failedStations = @()
foreach ($id in @('ocr','pygwalker','bookkeeping')) {
    try {
        if ($id -eq 'bookkeeping') {
            & $cmd -Id bookkeeping -Headless
            Test-Exit 'Bookkeeping start'
            if (-not [IO.File]::Exists((Join-Path $personal 'Life\Bookkeeping\bookkeeping.db'))) { throw 'Wrong database location' }
            & $cmd -Id bookkeeping -Action stop
            Test-Exit 'Bookkeeping stop'
            Write-Host 'Bookkeeping service, database and shutdown verified.'
        } else { Test-App $id }
    } catch {
        $failedStations += $id
        Write-Warning "$id failed: $($_.Exception.Message)"
    } finally {
        & $cmd -Id $id -Action stop
        if ($LASTEXITCODE) { $failedStations += "$id stop" }
    }
}
# Use the installed interpreter, notebook, Pandoc and OfficeCLI to complete
# the same two-step document task a user runs, after all staging has gone.
$review = Join-Path $root 'scripts\workflows\bootstrap_review.py'
$result = Join-Path $personal 'Study\Bootstrap-CI\cpu.json'
$word = Join-Path $personal 'Study\Bootstrap-CI\复算表.docx'
& $python -I -B -X utf8 $review --case CI --compute-only
Test-Exit 'Bootstrap CPU computation'
if (-not [IO.File]::Exists($result) -or [IO.File]::Exists($word) -or
    (Read-Local $result).stdout -notmatch 'resamples=256\s+mean=5\.000') { throw 'Invalid compute-only output' }
$originalTime = [IO.File]::GetLastWriteTimeUtc($result)
$originalHash = (Get-FileHash -LiteralPath $result).Hash
& $python -I -B -X utf8 $review --case CI
Test-Exit 'Resume Bootstrap document'
if ([IO.File]::GetLastWriteTimeUtc($result) -ne $originalTime -or
    (Get-FileHash -LiteralPath $result).Hash -ne $originalHash) { throw 'Rewrote a verified CPU result' }
if (-not [IO.File]::Exists($word)) { throw 'Word review not generated' }
& $state.paths.OfficeCli validate $word
Test-Exit 'OfficeCLI validation of generated Word document'
Write-Host 'Verified compute-only, unchanged CPU output on resume and generated Word document.'
if ($failedStations.Count) { throw "Failed stations: $($failedStations -join ', ')" }
Write-Host 'Verified installed Windows runtime, receipt, original files, settings, shortcuts and independent recovery.'
