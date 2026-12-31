import argparse
import time
from pathlib import Path

import pandas as pd

from app.extractor import extract
from app.schema import Agreement


PAUSE_SECONDS = 1
RETRYABLE_ERROR_RETRIES = 3


def is_retryable_error(error):
    status_code = getattr(error, "status_code", None)
    code = getattr(error, "code", None)
    message = str(error).lower()
    return (
        status_code in {429, 500, 503}
        or code in {429, 500, 503}
        or "429" in message
        or "500" in message
        or "503" in message
        or "rate limit" in message
        or "resource exhausted" in message
        or "resource_exhausted" in message
    )


def extract_with_retries(path):
    for attempt in range(RETRYABLE_ERROR_RETRIES + 1):
        try:
            return extract(path)
        except Exception as error:
            if is_retryable_error(error) and attempt < RETRYABLE_ERROR_RETRIES:
                time.sleep(5 * (2 ** attempt))
                continue
            raise


def main():
    parser = argparse.ArgumentParser(description="Extract metadata from PNG and DOCX files.")
    parser.add_argument("input_folder", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    if not args.input_folder.is_dir():
        parser.error(f"Input folder not found: {args.input_folder}")

    document_paths = sorted(
        (
            path
            for path in args.input_folder.iterdir()
            if path.is_file() and path.suffix.lower() in {".png", ".docx"}
        ),
        key=lambda path: path.name.lower(),
    )

    if not document_paths:
        parser.error("No PNG or DOCX files found.")

    rows = []
    for index, path in enumerate(document_paths):
        print(f"[{index + 1}/{len(document_paths)}] {path.name}")
        try:
            result = extract_with_retries(path)
            row = result.model_dump()
        except Exception as error:
            print(f" Failed: {error}")
            row = {"error": str(error)}

        row["file_name"] = path.stem
        rows.append(row)

        if index < len(document_paths) - 1:
            time.sleep(PAUSE_SECONDS)

    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    columns = ["file_name", *Agreement.model_fields]
    dataframe = pd.DataFrame(rows, columns=columns, dtype=object)
    dataframe.columns = [
        "file name",
        "Agreement Value",
        "Agreement Start Date",
        "Agreement End Date",
        "Renewal Notice (Days)",
        "Party One",
        "Party Two",
    ]
    dataframe.to_csv(args.output_csv, index=False)


if __name__ == "__main__":
    main()
