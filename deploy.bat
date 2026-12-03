@echo off
setlocal
set DEST=C:\s6752410005\deploy\PyJen005
if not exist "%DEST%" mkdir "%DEST%"
copy /Y build\add.py "%DEST%\add.py" >nul
if errorlevel 1 exit /b 1
python "%DEST%\add.py" 12 30 > "%DEST%\last-result.txt"
if errorlevel 1 exit /b 1
echo Deployed to %DEST%
type "%DEST%\last-result.txt"
exit /b 0
