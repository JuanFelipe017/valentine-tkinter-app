# Valentine Tkinter App

Small interactive desktop app built with Python and Tkinter.  
It shows a playful UI interaction using buttons, images, and animated GIFs.

## Features

- Dynamic button movement
- Image and text switching
- Animated GIF support
- Multiple windows

## Installation

### For Windows:
1. Download the file `main.exe` from the `dist/` folder.
2. Double-click to run the application.

### For macOS:
1. If you have a Mac, you should generate the `.app` file using PyInstaller in macOS:
   ```bash
   pyinstaller --onefile --windowed --add-data "assets:assets" main.py
