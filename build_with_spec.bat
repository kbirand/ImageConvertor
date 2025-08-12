@echo off
echo Building Image Converter executable with spec file...
echo.

REM Install dependencies if not already installed
pip install -r requirements.txt

echo.
echo Creating executable with PyInstaller using spec file...
pyinstaller ImageConverter.spec

echo.
echo Build complete! 
echo The executable is located in: dist\ImageConverter.exe
echo.
echo You can now distribute ImageConverter.exe as a standalone application!
echo.
pause
