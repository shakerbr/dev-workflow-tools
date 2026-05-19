# randPDFmaker

Generates realistic, academically-styled sample PDF documents with randomized content. Each document includes a title page, abstract, introduction with charts, body text with tables, conclusion, and references. Useful for testing PDF workflows, document parsers, or populating sample datasets.

## Requirements

- Python 3.7+

Install dependencies:

```bash
pip install faker reportlab matplotlib numpy requests
```

## What It Generates

Each run produces **5 multi-page PDF documents** containing:

- Styled title page with author name and date
- Inspirational quote
- Random image fetched from Unsplash
- Abstract with key bullet points
- Introduction with a matplotlib bar chart
- Body sections with a styled data table
- Conclusion with numbered takeaways
- References page

Output is saved to a timestamped folder under `Made/` (e.g., `Made/2026-05-19-14-30-00/`).

## Usage

Run the script from the `randPDFmaker` directory:

```bash
python RandPDFmaker.py
```

### Example

```
python RandPDFmaker.py

# Output:
# Made/2026-05-19-14-30-00/
#   ├── next_generation_synergy.pdf
#   ├── innovative_system_architecture.pdf
#   ├── scalable_parallel_solution.pdf
#   ├── adaptive_cloud_interface.pdf
#   └── robust_data_framework.pdf
```
