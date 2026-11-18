
from pathlib import Path

import fitz
from docx import Document


class ResumeParseError(Exception):
    """Custom exception for resume parsing errors."""
    pass


def extract_pdf_text(file_path: str) -> str:
    """
    Extract text from a PDF resume.
    """

    extracted_text = []

    try:
        with fitz.open(file_path) as pdf:

            for page in pdf:

                page_text = page.get_text("text")

                if page_text.strip():
                    extracted_text.append(page_text)

    except Exception as error:

        raise ResumeParseError(
            f"PDF extraction failed: {error}"
        ) from error

    return "\n".join(extracted_text)


def extract_docx_text(file_path: str) -> str:
    """
    Extract text from DOCX paragraphs and tables.
    """

    try:

        document = Document(file_path)

        extracted_text = []

        # Extract paragraphs
        for paragraph in document.paragraphs:

            if paragraph.text.strip():
                extracted_text.append(paragraph.text)

        # Extract tables
        for table in document.tables:

            for row in table.rows:

                row_text = [
                    cell.text.strip()
                    for cell in row.cells
                    if cell.text.strip()
                ]

                if row_text:
                    extracted_text.append(" | ".join(row_text))

        return "\n".join(extracted_text)

    except Exception as error:

        raise ResumeParseError(
            f"DOCX extraction failed: {error}"
        ) from error


def extract_txt_text(file_path: str) -> str:
    """
    Extract text from a TXT resume.
    """

    try:

        return Path(file_path).read_text(
            encoding="utf-8",
            errors="replace"
        )

    except Exception as error:

        raise ResumeParseError(
            f"TXT extraction failed: {error}"
        ) from error


def extract_text(file_path: str) -> str:
    """
    Main parser function.

    Detects the file extension and calls
    the appropriate extraction function.
    """

    path = Path(file_path)

    if not path.exists():

        raise ResumeParseError(
            "Resume file does not exist."
        )

    extension = path.suffix.lower()

    if extension == ".pdf":

        text = extract_pdf_text(str(path))

    elif extension == ".docx":

        text = extract_docx_text(str(path))

    elif extension == ".txt":

        text = extract_txt_text(str(path))

    else:

        raise ResumeParseError(
            "Unsupported format. Use PDF, DOCX or TXT."
        )

    if not text.strip():

        raise ResumeParseError(
            "No readable text found in the resume. "
            "Scanned PDFs require OCR."
        )

    return text.strip()
