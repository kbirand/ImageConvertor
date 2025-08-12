# 🖼️ Image Converter

A modern, cross-platform application for converting images to JPG format with support for HEIC, AVIF, PNG, TIFF, BMP, WebP, PDF, and 15+ other formats. Available for Windows, macOS, and Linux.

## ✨ Features

- **🎯 Smart Conversion**: Converts various image formats to high-quality JPG
- **📁 Batch Processing**: Process entire folders of images at once
- **🔄 Progress Tracking**: Real-time progress bar with conversion status
- **🖱️ Drag & Drop**: Drag folders directly to input/output fields
- **🎨 Transparency Handling**: PNG transparency converted to clean white background
- **⚡ Efficient Processing**: JPG files are copied (not re-encoded) to preserve quality
- **💻 GUI & CLI**: Both graphical and command-line interfaces available
- **📦 Standalone Executable**: No Python installation required for end users

## 🖥️ Screenshots

### GUI Interface
*Modern, intuitive interface with drag-and-drop support*

### Command Line Interface
*Simple CLI version with progress bar for automation*

## 🚀 Quick Start

### Option 1: Download Executable (Recommended)

#### Windows
1. Download the latest `ImageConverter_v2.exe` from [Releases](../../releases)
2. Double-click to run - no installation required!

#### macOS
1. Download the latest `ImageConverter.app` from [Releases](../../releases)
2. Double-click to run (may need to allow in Security & Privacy settings)

#### Usage
3. Drag folders to input/output fields or use Browse buttons
4. Click "Start Conversion" and watch the progress

### Option 2: Run from Source

#### Windows
```bash
# Clone the repository
git clone https://github.com/yourusername/ImageConverter.git
cd ImageConverter

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run GUI version
python convert_gui.py
```

#### macOS/Linux
```bash
# Clone the repository
git clone https://github.com/yourusername/ImageConverter.git
cd ImageConverter

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run GUI version
python convert_gui.py
```

## 📋 Requirements

### For Executable Users
#### Windows
- Windows 10/11
- No additional software required

#### macOS
- macOS 10.14+ (Mojave or later)
- No additional software required
- May need to allow app in Security & Privacy settings

### For Source Code Users
#### Windows
- Python 3.8+
- Virtual environment (recommended)
- Dependencies listed in `requirements.txt`

#### macOS
- Python 3.8+ (use `python3` command)
- Xcode Command Line Tools: `xcode-select --install`
- Virtual environment (recommended)
- Dependencies listed in `requirements.txt`

#### Linux
- Python 3.8+
- `python3-tk` package for GUI support
- Virtual environment (recommended)
- Dependencies listed in `requirements.txt`

## 🛠️ Installation

### Dependencies
```bash
pip install -r requirements.txt
```

**Core Dependencies:**
- `pillow>=10.0.0` - Image processing
- `pillow-heif>=0.15.0` - HEIC/HEIF support
- `tqdm>=4.64.0` - Progress bars
- `tkinterdnd2>=0.3.0` - Drag & drop functionality
- `pyinstaller>=5.13.0` - Executable building

## 🎯 Supported Formats

### Input Formats
- **HEIC/HEIF** - iPhone/modern camera photos
- **AVIF** - Next-generation image format
- **PNG** - With transparency support (converted to white background)
- **TIFF/TIF** - High-quality uncompressed images
- **BMP** - Windows bitmap format
- **WebP** - Google's modern web format
- **GIF** - Animated and static (first frame converted)
- **ICO** - Windows icon files
- **ICNS** - macOS icon files
- **PPM/PGM/PBM** - Netpbm formats
- **SGI** - Silicon Graphics images
- **TGA** - Truevision Targa files
- **PCX** - PC Paintbrush format
- **EPS** - Encapsulated PostScript (with Ghostscript)
- **PDF** - Portable Document Format (first page)
- **JPG/JPEG** - Copied as-is (no quality loss)

### Output Format
- **JPG** - High-quality (95% compression) with optimized file sizes

### Special Handling
- **Transparency**: PNG/GIF transparency → clean white background
- **Multi-page**: PDF/TIFF → first page/frame only
- **Color Modes**: All modes converted to RGB for JPG compatibility
- **Metadata**: EXIF data preserved when possible

## 🔧 Building from Source

### Windows
```bash
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Build GUI executable
.\build_gui.bat

# Build CLI executable
.\build_with_spec.bat
```

### macOS
```bash
# Prerequisites (one-time setup)
xcode-select --install  # Install command line tools
python3 -m venv venv    # Create virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Make build script executable
chmod +x build_mac.sh

# Build macOS app bundle
./build_mac.sh
```

#### macOS Build Output
- **Location**: `dist/ImageConverter.app`
- **Type**: Native macOS application bundle
- **Distribution**: Can be zipped and shared with other Mac users
- **Signing**: Unsigned apps require "Allow apps downloaded from anywhere" in Security settings

#### macOS-Specific Features
- **Retina Support**: High-resolution display compatibility
- **Native Look**: Uses macOS native UI elements
- **Folder Permissions**: Automatically requests access to selected folders
- **Dock Integration**: Shows in Dock with custom icon when running

### Linux (Ubuntu/Debian)
```bash
# Install tkinter support
sudo apt-get install python3-tk

# Follow macOS build process
./build_mac.sh  # Creates Linux executable
```

### Cross-Platform Notes
- **Windows**: Creates `.exe` files
- **macOS**: Creates `.app` bundles  
- **Linux**: Creates executable binaries
- **Important**: You must build on the target platform (Windows builds on Windows, macOS builds on macOS)
- **Dependencies**: All platforms use the same `requirements.txt`

## 📖 Usage

### GUI Version
1. **Launch** the application
2. **Set Input Folder**: Drag folder or click Browse
3. **Set Output Folder**: Drag folder or click Browse  
4. **Start Conversion**: Click the button and monitor progress
5. **View Results**: Check the log for conversion summary

### CLI Version
```bash
python convert.py
```
Follow the prompts to enter input and output folder paths.

## 🎨 Transparency Handling

PNG files with transparency are intelligently processed:
- **Transparent areas** → Clean white background
- **No pixel stretching** → Professional-looking results
- **Quality preserved** → Original image quality maintained

## ⚙️ Technical Details

### Architecture
- **GUI Framework**: Tkinter with modern styling
- **Image Processing**: Pillow (PIL) with HEIF support
- **Progress Tracking**: tqdm for real-time feedback
- **Threading**: Non-blocking UI during conversion
- **Packaging**: PyInstaller for standalone executables

### Performance
- **Efficient**: JPG files copied without re-encoding
- **Fast**: Multi-threaded processing keeps UI responsive
- **Memory Optimized**: Processes images one at a time
- **Error Handling**: Graceful failure with detailed logging

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Issues & Support

- **Bug Reports**: [Open an issue](../../issues/new?template=bug_report.md)
- **Feature Requests**: [Request a feature](../../issues/new?template=feature_request.md)
- **Questions**: [Start a discussion](../../discussions)

## 📊 Project Stats

![GitHub release](https://img.shields.io/github/v/release/yourusername/ImageConverter)
![GitHub downloads](https://img.shields.io/github/downloads/yourusername/ImageConverter/total)
![GitHub stars](https://img.shields.io/github/stars/yourusername/ImageConverter)
![GitHub license](https://img.shields.io/github/license/yourusername/ImageConverter)

## 🏆 Acknowledgments

- **Pillow Team** - Excellent image processing library
- **HEIF Support** - pillow-heif for iPhone photo compatibility
- **Progress Bars** - tqdm for beautiful progress visualization
- **Drag & Drop** - tkinterdnd2 for enhanced user experience

---

**Made with ❤️ for easy image conversion**
