# Stage 02 — Document Parsing

## What this stage means in RAG

Parsing turns raw files (PDF, HTML, Office, scans) into **text and structure** the rest of the pipeline can chunk and embed. Poor extraction caps retrieval quality: layout errors, missed tables, and OCR mistakes become empty or misleading chunks.

## Technique landscape

- **PDF** — trade speed, dependencies, and table fidelity (lightweight extractors vs layout-aware models).
- **Web** — main-article extraction vs full DOM control for bespoke sites.
- **Office** — preserve headings and tables as records where possible.
- **OCR** — classical engines for clean scans vs neural OCR for noise and multilingual text.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What's your input format?] --> B{PDF}
    A --> C{HTML / Web}
    A --> D{Office .docx/.xlsx}
    A --> E{Scanned image}

    B --> B1{Need tables?}
    B1 -->|No, just text| B2[pypdf — zero deps, works everywhere]
    B1 -->|Yes, simple bordered| B3[pdfplumber — heuristic table finder]
    B1 -->|Yes, complex / AI| B4[Docling — 97% accuracy, layout-aware]
    B -->|Speed matters most| B5[PyMuPDF — fastest, good quality]

    C -->|Clean article extraction| C1[trafilatura — best F1, metadata]
    C -->|Custom per-site logic| C2[BeautifulSoup — full control]

    E -->|Clean English docs| E1[Tesseract — fast, lightweight]
    E -->|Noisy / multilingual| E2[EasyOCR — deep learning, 80+ langs]
```

## Tool summary

| Notebook | Tool | When to reach for it |
|----------|------|---------------------|
| `01_pypdf_extraction` | pypdf | Zero-dependency environments (Lambda, containers). Clean text from simple PDFs. |
| `02_pymupdf_extraction` | PyMuPDF | Speed-sensitive batch processing. Good text + table extraction. |
| `03_pdfplumber_tables` | pdfplumber | Bordered tables with cell-level precision. |
| `04_docling_layout` | Docling | Complex tables, full document layout, AI-powered accuracy. |
| `05_html_trafilatura` | trafilatura | Web crawl content — best boilerplate removal, metadata extraction. |
| `06_html_beautifulsoup` | BeautifulSoup | Custom per-site parsing where you need full HTML control. |
| `07_office_formats` | python-docx, openpyxl | Word and Excel files — heading hierarchy, table-as-records. |
| `08_ocr_tesseract` | Tesseract | High-volume OCR on clean English documents. |
| `09_ocr_easyocr` | EasyOCR | Noisy scans, rotated text, multilingual documents. |

## Practical defaults

- **PDF text → PyMuPDF** (speed + quality sweet spot)
- **PDF tables → Docling** if accuracy matters, **pdfplumber** if you want something lighter
- **HTML → trafilatura** (no reason not to, it's fast and accurate)
- **OCR → Tesseract** unless you're dealing with non-English or degraded scans

## Data flow

All notebooks read from `data/.cache/*.pdf` (produced by Stage 01) and save parsed output to `data/.cache/` for Stage 03.
