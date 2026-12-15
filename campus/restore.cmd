@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; $name='NEU-Hunnan.blend'; $target=Join-Path (Get-Location) $name; if (Test-Path -LiteralPath $target) {throw 'A model already exists. Rename it first.'}; $tmp=$target+'.'+[guid]::NewGuid()+'.partial'; try {$out=[IO.File]::Open($tmp,'CreateNew','Write'); try {1..18 | ForEach-Object {$p=Join-Path (Get-Location) ('NEU-Hunnan.blend.{0:D3}' -f $_); $f=[IO.File]::OpenRead($p); try {$f.CopyTo($out)} finally {$f.Dispose()}}} finally {$out.Dispose()}; if ((Get-FileHash -LiteralPath $tmp -Algorithm SHA256).Hash -ne 'c4da11c0c7ae892068db81826d0b17738d7eb8390400e2e9c17161c8e250b528') {throw 'Checksum mismatch. Download all parts again.'}; [IO.File]::Move($tmp,$target); Write-Host 'Verified NEU-Hunnan.blend'} finally {if (Test-Path -LiteralPath $tmp) {Remove-Item -LiteralPath $tmp}}"
if errorlevel 1 echo Unable to assemble the model. The files have not been replaced.
pause
