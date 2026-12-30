from pathlib import Path
import subprocess
import tempfile

from app.config import SOFFICE_PATH


def load_document(path):
    """Read a PNG or convert a DOCX to PDF and return (bytes, MIME type)."""
    document_path = Path(path)
    if not document_path.is_file():
        raise FileNotFoundError(f"Document not found: {document_path}")

    suffix = document_path.suffix.lower()

    if suffix == ".png":
        return document_path.read_bytes(), "image/png"

    if suffix == ".docx":
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)
            result = subprocess.run(
                [
                    SOFFICE_PATH,
                    f"-env:UserInstallation={(output_dir / 'profile').as_uri()}",
                    "--headless",
                    "--convert-to",
                    "pdf",
                    "--outdir",
                    str(output_dir),
                    str(document_path),
                ],
                check=True,
                timeout=120,
                capture_output=True,
                text=True,
            )

            pdf_path = output_dir / f"{document_path.stem}.pdf"
            if not pdf_path.is_file():
                libreoffice_output = (result.stderr or result.stdout or "No output").strip()
                raise RuntimeError(
                    f"LibreOffice did not create the converted PDF: {pdf_path.name}. "
                    f"LibreOffice output: {libreoffice_output}"
                )

            return pdf_path.read_bytes(), "application/pdf"

    raise ValueError(
        f"Unsupported document type '{suffix or 'no extension'}'. "
        "Only .png and .docx files are supported."
    )
