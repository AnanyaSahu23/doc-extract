from fastapi import FastAPI, HTTPException, Request


app = FastAPI()


@app.exception_handler(ValueError)
async def unsupported_document_handler(request: Request, exc: ValueError):
    raise HTTPException(status_code=400, detail=str(exc))


@app.exception_handler(FileNotFoundError)
async def document_not_found_handler(request: Request, exc: FileNotFoundError):
    raise HTTPException(status_code=404, detail=str(exc))


@app.exception_handler(RuntimeError)
async def conversion_output_handler(request: Request, exc: RuntimeError):
    raise HTTPException(status_code=502, detail=str(exc))
