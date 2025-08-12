@echo off
echo Building Image Converter GUI executable...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies if not already installed
pip install -r requirements.txt

echo.
echo Creating GUI executable with PyInstaller...
pyinstaller ImageConverterGUI.spec

echo.
echo Build complete! 
echo The GUI executable is located in: dist\ImageConverterGUI.exe
echo.
echo This is a windowed application - no console window will appear.
echo You can now distribute ImageConverterGUI.exe as a standalone GUI application!
echo.
pause
