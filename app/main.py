import shutil
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse
from app.extractor import extract
from app.schema import Agreement


app = FastAPI(title="Agreement Metadata Extractor")


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@app.post("/extract", response_model=Agreement)
def extract_metadata(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in {".png", ".docx"}:
        raise HTTPException(415, "Only .png and .docx files are supported.")

    with tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir) / f"upload{suffix}"
        with path.open("wb") as out:
            shutil.copyfileobj(file.file, out)

        try:
            return extract(path)
        except ValueError as error:
            raise HTTPException(422, str(error))
        except Exception as error:
            print(f"Extraction failed: {error}")
            raise HTTPException(502, "Extraction failed. Please try again.")


@app.exception_handler(ValueError)
async def unsupported_document_handler(request: Request, exc: ValueError):
    raise HTTPException(status_code=400, detail=str(exc))


@app.exception_handler(FileNotFoundError)
async def document_not_found_handler(request: Request, exc: FileNotFoundError):
    raise HTTPException(status_code=404, detail=str(exc))


@app.exception_handler(RuntimeError)
async def conversion_output_handler(request: Request, exc: RuntimeError):
    raise HTTPException(status_code=502, detail=str(exc))
