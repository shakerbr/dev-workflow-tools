# pdf2img

Converts PDF files to JPG images using `pdf2image` and Poppler. Each PDF is converted at 600 DPI, with the first page saved as `_face.jpg` and the second page saved as `_back.jpg`.

## Requirements

- Python 3.7+
- [pdf2image](https://pypi.org/project/pdf2image/)
- [Poppler](https://github.com/oschwartz10612/poppler-windows/releases) (system dependency)

### Install Python package

```bash
pip install pdf2image
```

### Install Poppler

**Windows:**
Download from [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases), extract it, and update the `POPPLER_PATH` variable in the script:

```python
POPPLER_PATH = r"C:\Program Files\poppler-25.07.0\Library\bin"
```

**macOS:**
```bash
brew install poppler
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt install poppler-utils
```

> **Note:** On macOS and Linux, you can remove the `poppler_path` parameter from the `convert_from_path()` call in the script since Poppler is available on the system PATH.

## Usage

Place your PDF files in the same directory as the script, then run:

```bash
python pdf_to_jpg_converter.py
```

Converted images are saved to a `converted_images/` folder, with a subfolder for each PDF.

### Example

```
# Before
invoice.pdf
receipt.pdf

# After running the script
invoice.pdf
receipt.pdf
converted_images/
├── invoice/
│   ├── invoice_face.jpg
│   └── invoice_back.jpg
└── receipt/
    ├── receipt_face.jpg
    └── receipt_back.jpg
```
