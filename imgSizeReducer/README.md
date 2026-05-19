# imgSizeReducer

A batch image size reducer that shrinks images from megabytes to kilobytes while preserving visual quality. Supports resizing, format conversion, and a wide range of input formats including HEIC/HEIF (Apple device photos).

## Requirements

- Python 3.7+
- Dependencies listed in `requirements.txt`:
  - `Pillow>=10.0.0`
  - `pillow-heif>=0.13.0`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Supported Formats

`.jpg`, `.jpeg`, `.png`, `.webp`, `.heic`, `.heif`, `.bmp`, `.tiff`, `.tif`

## Usage

### Basic (process default input folder)

Place images in a folder named `IMGs2reduce` and run:

```bash
python reduce.py
```

Reduced images are saved to `resultedIMGs/`.

### Process a specific file or directory

```bash
python reduce.py -i path/to/images
```

### Common options

| Flag | Description | Default |
|------|-------------|---------|
| `-i`, `--input` | Input file or directory | `IMGs2reduce` |
| `-o`, `--output` | Output directory | `resultedIMGs` |
| `-q`, `--quality` | JPEG/WebP quality (1-100) | `85` |
| `--scale` | Scale factor (e.g. `0.5` for 50%) | — |
| `--max-width` | Max width in pixels | — |
| `--max-height` | Max height in pixels | — |
| `-f`, `--format` | Output format (`jpg`, `png`, `webp`) | same as input |
| `--delete-original` | Remove originals after processing | off |

### Examples

```bash
# Reduce a single image to 75% quality
python reduce.py -i photo.jpg -q 75

# Scale all images in a folder to 50% size
python reduce.py -i photos --scale 0.5

# Resize to max 1920px wide and convert to WebP
python reduce.py -i photos --max-width 1920 -f webp

# Process folder and delete originals
python reduce.py -i photos --delete-original
```
