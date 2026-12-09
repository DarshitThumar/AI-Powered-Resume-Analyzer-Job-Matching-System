
import pytest
import pymupdf

from src.parsers.pdf_parser import PDFParser
from src.utils.exceptions import (
    InvalidPDFError,
    EmptyResumeError,
)


@pytest.fixture
def parser():
    return PDFParser()


# Test 1: Valid PDF
def test_valid_pdf(parser, tmp_path):
    pdf_path = tmp_path / "resume.pdf"

    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text(
            (50, 50),
            "Python Machine Learning SQL"
        )
        doc.save(str(pdf_path))

    text = parser.extract_text(str(pdf_path))

    assert "Python" in text
    assert "Machine Learning" in text
    assert "SQL" in text


# Test 2: PDF does not exist
def test_missing_pdf(parser, tmp_path):
    pdf_path = tmp_path / "missing.pdf"

    with pytest.raises(FileNotFoundError):
        parser.extract_text(str(pdf_path))

# Test 3: Invalid file extension
def test_invalid_extension(parser, tmp_path):
    file_path = tmp_path / "resume.txt"
    file_path.write_text("Sample resume")

    with pytest.raises(InvalidPDFError):
        parser.extract_text(str(file_path))


# Test 4: Corrupted PDF
def test_corrupted_pdf(parser, tmp_path):
    pdf_path = tmp_path / "corrupted.pdf"
    pdf_path.write_bytes(b"This is not a valid PDF")

    with pytest.raises(InvalidPDFError):
        parser.extract_text(str(pdf_path))


# Test 5: Empty PDF
def test_empty_pdf(parser, tmp_path):
    pdf_path = tmp_path / "empty.pdf"

    with pymupdf.open() as doc:
        doc.new_page()
        doc.save(str(pdf_path))

    with pytest.raises(EmptyResumeError):
        parser.extract_text(str(pdf_path))
