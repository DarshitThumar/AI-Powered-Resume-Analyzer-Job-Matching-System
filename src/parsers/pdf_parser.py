from pathlib import Path

import pymupdf

from config import MAX_PDF_SIZE_MB

from src.utils.exceptions import (
    InvalidPDFError,
    EmptyResumeError
)


class PDFParser:

    def extract_text(self, file_path: str) -> str:

        path = Path(file_path)

        if not path.is_file():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        if path.suffix.lower() != ".pdf":
            raise InvalidPDFError(
                "Only PDF files are supported."
            )

        if path.stat().st_size > MAX_PDF_SIZE_MB * 1024 * 1024:
            raise InvalidPDFError("PDF file is too large.")

        return self.extract_from_bytes(path.read_bytes())

    def extract_from_bytes(self, file_bytes: bytes) -> str:

        if not file_bytes:
            raise InvalidPDFError("PDF file is empty.")

        if len(file_bytes) > MAX_PDF_SIZE_MB * 1024 * 1024:
            raise InvalidPDFError("PDF file is too large.")

        try:
            with pymupdf.open(
                stream=file_bytes,
                filetype="pdf"
            ) as document:

                if not document.is_pdf:
                    raise InvalidPDFError(
                        "Invalid PDF format."
                    )

                if document.needs_pass:
                    raise InvalidPDFError(
                        "Password-protected PDF is not supported."
                    )

                text = "\n".join(
                    page.get_text(sort=True)
                    for page in document
                )

        except (pymupdf.FileDataError, RuntimeError) as error:
            raise InvalidPDFError(
                "Unable to read PDF."
            ) from error

        if not text.strip():
            raise EmptyResumeError(
                "No extractable text found. "
                "Scanned resumes require OCR."
            )

        return text.strip()