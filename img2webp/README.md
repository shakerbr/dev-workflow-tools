# img2webp

A simple Python script to batch-convert images in the current directory from JPG, JPEG, and PNG formats to WebP. Original files are automatically deleted after successful conversion.

## Requirements

- Python 3.7+
- [Pillow](https://pypi.org/project/Pillow/)

Install dependencies:

```bash
pip install Pillow
```

## Usage

Place the script in the directory containing the images you want to convert, then run:

```bash
python image_converter.py
```

The script will:

1. Scan the current working directory for `.jpg`, `.jpeg`, and `.png` files.
2. Convert each image to WebP format (quality 80).
3. Delete the original file after conversion.

### Example

```
# Before
photo.jpg
banner.png
logo.jpeg

# After running the script
photo.webp
banner.webp
logo.webp
```
