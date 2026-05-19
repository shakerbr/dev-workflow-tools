<div align="center">

# dev-workflow-tools

**A growing collection of Python utilities for automating everyday development tasks.**

Each tool is self-contained, lightweight, and designed to be run independently — no heavy frameworks, no complex setup.

[![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](#license)

</div>

---

## Tools

| Tool | Description | Key Features |
|------|-------------|--------------|
| [**img2webp**](img2webp/) | Batch-convert images to WebP and replace originals | JPG/PNG input, automatic cleanup |
| [**imgSizeReducer**](imgSizeReducer/) | Shrink image file sizes while preserving quality | Resize, format conversion, HEIC support |
| [**pdf2img**](pdf2img/) | Extract PDF pages as high-resolution JPGs | 600 DPI output, per-PDF folders |
| [**randPDFmaker**](randPDFmaker/) | Generate realistic sample PDF documents | Charts, tables, styled layouts |

> More tools coming soon.

---

## Getting Started

### Prerequisites

- Python 3.7 or higher
- `pip` (Python package manager)

### Clone and set up

```bash
git clone https://github.com/shakerbr/dev-workflow-tools.git
cd dev-workflow-tools
```

### Install dependencies

Each tool manages its own dependencies. Navigate to a tool's directory and install:

```bash
# img2webp
cd img2webp && pip install Pillow

# imgSizeReducer
cd imgSizeReducer && pip install -r requirements.txt

# pdf2img (requires Poppler on your system — see tool README)
cd pdf2img && pip install pdf2image

# randPDFmaker
cd randPDFmaker && pip install faker reportlab matplotlib numpy requests
```

### Run a tool

```bash
cd img2webp
python image_converter.py
```

Refer to each tool's README for full usage details and available options.

---

## Project Structure

```
dev-workflow-tools/
├── img2webp/            # Image-to-WebP converter
├── imgSizeReducer/      # Image size reducer
├── pdf2img/             # PDF-to-image converter
├── randPDFmaker/        # Random PDF generator
├── .gitignore
└── README.md
```

---

## Contributing

Contributions are welcome. To add a new tool or improve an existing one:

1. Fork this repository.
2. Create a feature branch (`git checkout -b my-new-tool`).
3. Commit your changes.
4. Push to the branch and open a Pull Request.

Each tool should be self-contained in its own directory with its own README and dependency file.

---

## License

This project is licensed under the [MIT License](LICENSE).
