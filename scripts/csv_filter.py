from __future__ import annotations

import csv
from pathlib import Path


def ensure_sample(csv_path: Path) -> None:
    if csv_path.exists():
        return
    rows = [
        {"name": "Ava", "age": "28", "city": "Melbourne"},
        {"name": "Liam", "age": "22", "city": "Sydney"},
        {"name": "Mia", "age": "35", "city": "Perth"},
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)


def filter_age(input_csv: Path, output_csv: Path, min_age: int = 25) -> int:
    count = 0
    with input_csv.open("r", encoding="utf-8") as fin, output_csv.open(
        "w", newline="", encoding="utf-8"
    ) as fout:
        rdr = csv.DictReader(fin)
        w = csv.DictWriter(fout, fieldnames=rdr.fieldnames)
        w.writeheader()
        for row in rdr:
            if int(row["age"]) >= min_age:
                w.writerow(row)
                count += 1
    return count


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    src = base / "people.csv"
    dst = base / "people_filtered.csv"
    ensure_sample(src)
    kept = filter_age(src, dst, min_age=25)
    print(f"Filtered rows written to {dst} (kept {kept}).")
