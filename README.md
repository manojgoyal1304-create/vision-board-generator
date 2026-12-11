# Aesthetic Polaroid Vision Board Generator

A beginner-friendly Python project that automatically turns a folder of photos into a pastel Polaroid collage.

## Features
- **Auto-Image Detection:** Automatically loads `.jpg`, `.jpeg`, `.png`, and `.webp` files from the project folder.
- **Polaroid Framing & Tilt:** Resizes photos into squares, adds classic white Polaroid borders, and rotates them at aesthetic scrapbook angles.
- **Custom Background & Caption:** Places the collage onto a pastel pink canvas with custom title text.

## Tech Stack
- **Python 3**
- **Pillow (PIL)** for image processing, resizing, rotation, and layer compositing

## How to Run
1. Install Pillow:
   ```bash
   pip install pillow
   ```
2. Place 4 photos inside the project folder alongside `scrapbook.py`.
3. Run the script:
   ```bash
   python scrapbook.py
   ```

