import argparse
from pathlib import Path

import pandas as pd

FIELDS = {  
    "Aggrement Value": "Agreement Value",
    "Aggrement Start Date": "Agreement Start Date",
    "Aggrement End Date": "Agreement End Date",
    "Renewal Notice (Days)": "Renewal Notice (Days)",
    "Party One": "Party One",
    "Party Two": "Party Two",
}


def read_rows(path, name_column):
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    frame = frame.apply(lambda column: column.str.strip())
    return frame.set_index(name_column, verify_integrity=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("labels", type=Path)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/metrics.csv"))
    args = parser.parse_args()

    labels = read_rows(args.labels, "File Name")
    predictions = read_rows(args.predictions, "file name")

    missing = labels.index.difference(predictions.index)
    extra = predictions.index.difference(labels.index)
    if len(missing):
        print("No prediction (counted as wrong):", list(missing))
    if len(extra):
        print("No label (ignored):", list(extra))

    results = []
    for label_column, prediction_column in FIELDS.items():
        correct = 0
        for name in labels.index:
            expected = labels.at[name, label_column]
            actual = (predictions.at[name, prediction_column]
                      if name in predictions.index else None)
            if actual == expected:
                correct += 1
            else:
                print(f"{label_column} | {name}: expected {expected!r}, got {actual!r}")

        results.append({"field": label_column, "correct": correct,
                        "total": len(labels), "recall": correct / len(labels)})

    table = pd.DataFrame(results)
    print(table.to_string(index=False))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()