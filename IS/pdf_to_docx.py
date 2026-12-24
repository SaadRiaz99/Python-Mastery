"""Convert a text-based PDF into a .docx file using pypdf and python-docx.

Usage:
    python pdf_to_docx.py [input.pdf] [output.docx]

With no arguments, converts 'IS LAB MANUAL SZ.pdf' next to this script into
'IS LAB MANUAL SZ.docx'.
"""

import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt
from pypdf import PdfReader

DEFAULT_PDF = Path(__file__).with_name('IS LAB MANUAL SZ.pdf')

# Wingdings/Symbol bullet characters sometimes produced by PDF text extraction.
BULLET_REPLACEMENTS = {
    '\uf0b7': '\u2022',  # Wingdings bullet -> Unicode bullet
    '\uf0a7': '\u2022',
    '\uf0d8': '\u2022',
}


def clean_line(line: str) -> str:
    for source, target in BULLET_REPLACEMENTS.items():
        line = line.replace(source, target)
    return line.rstrip()


def convert(pdf_path: Path, docx_path: Path) -> None:
    reader = PdfReader(str(pdf_path))
    document = Document()

    for page_number, page in enumerate(reader.pages, start=1):
        if page_number > 1:
            document.add_page_break()

        text = page.extract_text(extraction_mode='layout') or ''
        for line in text.splitlines():
            line = clean_line(line)
            if not line.strip():
                continue
            paragraph = document.add_paragraph()
            run = paragraph.add_run(line)
            is_code = line.startswith((' ', '\t'))
            run.font.name = 'Consolas' if is_code else 'Calibri'
            run.font.size = Pt(10)

    document.save(str(docx_path))
    print(f'Converted {pdf_path.name} ({len(reader.pages)} pages) -> {docx_path.name}')


def main() -> None:
    pdf_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    docx_path = Path(sys.argv[2]) if len(sys.argv) > 2 else pdf_path.with_suffix('.docx')
    convert(pdf_path, docx_path)


if __name__ == '__main__':
    main()
