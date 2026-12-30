from pathlib import Path

from docx2python import docx2python


def load_document(path):
    """Return (bytes, MIME type) for a PNG or DOCX file."""
    document_path = Path(path)
    if not document_path.is_file():
        raise FileNotFoundError(f"Document not found: {document_path}")

    suffix = document_path.suffix.lower()

    if suffix == ".png":
        return document_path.read_bytes(), "image/png"

    if suffix == ".docx":
        with docx2python(document_path) as doc:
            text = doc.text

        if not text.strip():
            raise ValueError("No text found in the DOCX file.")

        return text.encode("utf-8"), "text/plain"

    raise ValueError(
        f"Unsupported document type '{suffix or 'no extension'}'. "
        "Only .png and .docx files are supported."
    )
