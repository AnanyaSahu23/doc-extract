import subprocess

from fastapi import FastAPI, HTTPException, Request


app = FastAPI()


@app.exception_handler(ValueError)
async def unsupported_document_handler(request: Request, exc: ValueError):
    raise HTTPException(status_code=400, detail=str(exc))


@app.exception_handler(FileNotFoundError)
async def document_or_soffice_not_found_handler(request: Request, exc: FileNotFoundError):
    raise HTTPException(status_code=404, detail=str(exc))


@app.exception_handler(subprocess.TimeoutExpired)
async def conversion_timeout_handler(request: Request, exc: subprocess.TimeoutExpired):
    raise HTTPException(
        status_code=504,
        detail="LibreOffice timed out while converting the document.",
    )


@app.exception_handler(subprocess.CalledProcessError)
async def conversion_failed_handler(request: Request, exc: subprocess.CalledProcessError):
    output = (exc.stderr or exc.stdout or "No output").strip()
    raise HTTPException(
        status_code=502,
        detail=f"LibreOffice conversion failed: {output or 'unknown error'}",
    )


@app.exception_handler(RuntimeError)
async def conversion_output_handler(request: Request, exc: RuntimeError):
    raise HTTPException(status_code=502, detail=str(exc))
