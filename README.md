# Doc Extract

Extracts rental agreement metadata from PNG images and DOCX text documents.

## Setup

```bash
pip install -r requirements.txt
```

Configure `GEMINI_API_KEY` and optionally `MODEL_NAME` in `.env`.

## Usage

```bash
python -m app.extractor path/to/document.docx
```

DOCX loading extracts document text only. Images embedded inside DOCX files are not read.
