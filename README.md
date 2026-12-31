# Agreement Metadata Extractor

Extracts six fields from rental agreements (`.png` scans or `.docx`), whatever their template:
Agreement Value, Start Date, End Date, Renewal Notice (Days), Party One and Party Two.

## Approach

`upload → loader → Gemini (multimodal LLM) with a structured schema → JSON`

- PNG images go directly to the model, so there is no separate OCR step.
- DOCX files are converted to text with `docx2python`.
- A Pydantic schema defines each field and its meaning.
- No regex or template-specific extraction rules are used.
- No model is trained: the dataset is too small to train one reliably.

## Setup

Requires Python 3.11 or later and a Gemini API key from Google AI Studio.

```bash
git clone <your-repo-url>
cd <repo-folder>
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env    # then add your API key
```

`.env` settings:

```
GEMINI_API_KEY=your_key_here
MODEL_NAME=gemini-3.8-flash
```

The dataset is not included. Place it like this:

```
data/train/   data/test/   data/train.csv   data/test.csv
```

## Run predictions and evaluation

```bash
python -m scripts.predict data/train outputs/train_predictions.csv
python -m scripts.evaluate data/train.csv outputs/train_predictions.csv --output outputs/train_metrics.csv

python -m scripts.predict data/test outputs/test_predictions.csv
python -m scripts.evaluate data/test.csv outputs/test_predictions.csv --output outputs/test_metrics.csv
```

Model output can vary slightly between runs.

## REST API

```bash
python -m uvicorn app.main:app
```

- Web page: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs

`POST /extract` takes a `.png` or `.docx` file in the form field `file`.

```bash
curl -F "file=@path/to/agreement.png" http://127.0.0.1:8000/extract
```

Example response (illustrative values):

```json
{
  "agreement_value": 10000,
  "start_date": "01.01.2020",
  "end_date": "30.11.2020",
  "renewal_notice": 30,
  "party_one": "A. Kumar",
  "party_two": "B. Sharma"
}
```

| Status | Meaning |
|---|---|
| 415 | Unsupported file type |
| 422 | File could not be processed |
| 502 | Extraction failed (for example, a model API error) |

## Results

Scoring: exact match, ignoring surrounding spaces. A labelled file with no prediction counts as wrong.
Recall = correct / (correct + wrong or not extracted).

| Field | Train recall | Test recall |
|---|---|---|
| Agreement Value | TODO | TODO |
| Agreement Start Date | TODO | TODO |
| Agreement End Date | TODO | TODO |
| Renewal Notice (Days) | TODO | TODO |
| Party One | TODO | TODO |
| Party Two | TODO | TODO |

### Test predictions

TODO: paste the rows of `outputs/test_predictions.csv` as a table.

## Dataset issues found

- `train.csv` contains impossible dates: 31.11.2009, 31.04.2011 and 31.02.2011.
- `24158401-Rental-Agreement` is labelled in `train.csv`, but the file is in the test folder.
- `46239065-Standard-Rental-Agreement-...` has no label in `train.csv`.
- TODO (confirm first): the labels for `54770958` and `54945838` appear to be swapped.

## Limitations

- Images embedded inside DOCX files are not read.
- Only `.png` and `.docx` are supported.
- Documents are sent to the Gemini API. On the free tier, the data may be used to improve Google's products, so do not upload confidential agreements.
- The test set is very small, so one mistake changes a recall score a lot.