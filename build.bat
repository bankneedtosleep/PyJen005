@echo off
setlocal
python -m py_compile add.py test_add.py
if errorlevel 1 exit /b 1
if not exist build mkdir build
copy /Y add.py build\add.py >nul
echo PyJen005 build ok> build\BUILD_OK.txt
echo Build succeeded
exit /b 0
