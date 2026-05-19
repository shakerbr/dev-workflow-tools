# dev-workflow-tools

A collection of Python utility scripts for automating daily image and document workflows.

## Scripts

| Script | Description |
|--------|-------------|
| [img2webp](img2webp/) | Batch-convert images (JPG/PNG) to WebP and replace originals |
| [imgSizeReducer](imgSizeReducer/) | Reduce image file sizes with resizing, format conversion, and HEIC support |
| [pdf2img](pdf2img/) | Convert PDF pages to high-resolution JPG images |
| [randPDFmaker](randPDFmaker/) | Generate realistic sample PDF documents with charts, tables, and images |

## Getting Started

### Clone the repository

```bash
git clone https://github.com/shakerbr/dev-workflow-tools.git
cd dev-workflow-tools
```

### Install dependencies

Each script has its own dependencies. Navigate to the subdirectory and install as needed:

```bash
# img2webp
cd img2webp && pip install Pillow

# imgSizeReducer
cd imgSizeReducer && pip install -r requirements.txt

# pdf2img
cd pdf2img && pip install pdf2image
# (also requires Poppler installed on your system)

# randPDFmaker
cd randPDFmaker && pip install faker reportlab matplotlib numpy requests
```

### Run a script

```bash
cd img2webp
python image_converter.py
```

See each script's README for detailed usage instructions and available options.

## Requirements

- Python 3.7+
- Individual dependencies listed in each subdirectory's README
