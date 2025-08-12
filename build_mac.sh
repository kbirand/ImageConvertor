#!/bin/bash
# Build script for macOS
echo "Building Image Converter for macOS..."
echo

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo
echo "Creating macOS app bundle with PyInstaller..."
pyinstaller ImageConverterMac.spec

echo
echo "Build complete!"
echo "The macOS app is located in: dist/ImageConverter.app"
echo
echo "You can now distribute ImageConverter.app as a standalone macOS application!"
echo "Note: The app may need to be signed for distribution outside the Mac App Store."
