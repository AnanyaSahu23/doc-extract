import sys

from google import genai
from google.genai import types

try:
    from app.config import GEMINI_API_KEY, MODEL_NAME
    from app.loader import load_document
    from app.prompt import PROMPT
    from app.schema import Agreement
except ModuleNotFoundError:
    from config import GEMINI_API_KEY, MODEL_NAME
    from loader import load_document
    from prompt import PROMPT
    from schema import Agreement


client = genai.Client(api_key=GEMINI_API_KEY)


def extract(path):
    document_bytes, mime_type = load_document(path)
    document_part = types.Part.from_bytes(data=document_bytes, mime_type=mime_type)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[PROMPT, document_part],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Agreement,
        ),
    )

    if response.parsed is None:
        raise RuntimeError(f"Gemini did not return a parsed Agreement. Response: {response.text}")

    return response.parsed


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python app/extractor.py <document-path>")

    result = extract(sys.argv[1])
    print(result.model_dump_json(indent=2))
