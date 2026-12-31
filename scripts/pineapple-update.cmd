@echo off
setlocal
rem Let Windows PowerShell 5.1 discover its own modules when launched from pwsh.
set "PSModulePath="
rem Release staging pins the exact updater bytes. Never unblock other files.
set "ps=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if exist "%SystemRoot%\Sysnative\WindowsPowerShell\v1.0\powershell.exe" set "ps=%SystemRoot%\Sysnative\WindowsPowerShell\v1.0\powershell.exe"
set "PINEAPPLE_SCRIPT=%~dp0pineapple-windows.ps1"
"%ps%" -NoLogo -NoProfile -ExecutionPolicy RemoteSigned -Command "$ErrorActionPreference='Stop'; $p=$env:PINEAPPLE_SCRIPT; if ((Get-Item -LiteralPath $p).Attributes -band [IO.FileAttributes]::ReparsePoint -or (Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash -ne '__UPDATER_SHA256__') { throw 'Invalid updater. Extract a trusted release package again.' }; Unblock-File -LiteralPath $p; & $p"
set "result=%ERRORLEVEL%"
if not "%result%"=="0" echo Update failed. See the error above and the included Windows guide.
if /i not "%~1"=="--no-pause" pause
exit /b %result%
