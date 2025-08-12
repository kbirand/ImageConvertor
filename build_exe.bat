@echo off
echo Building Image Converter executable...
echo.

REM Install dependencies if not already installed
pip install -r requirements.txt

echo.
echo Creating executable with PyInstaller...
pyinstaller --onefile --console --name "ImageConverter" --icon=NONE convert.py

echo.
echo Build complete! 
echo The executable is located in: dist\ImageConverter.exe
echo.
pause
