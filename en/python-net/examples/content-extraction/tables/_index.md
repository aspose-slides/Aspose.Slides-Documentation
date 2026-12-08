---
title: "Extract Table Data"
type: docs
weight: 40
url: /python-net/examples/content-extraction/tables/
description: "Export the text and coordinates of editable PowerPoint table cells to JSON and CSV."
---

Export the text and coordinates of editable PowerPoint table cells to JSON and CSV.

## Run the example

Download and extract [example.zip](example.zip). The archive includes the editable input presentation and the complete script.

Follow [Run the Python Examples](/slides/python-net/examples/getting-started/) for the Windows or Debian 12 commands and the native prerequisites. Use the supplied `requirements.txt` to install the pinned `aspose.slides==26.11.0` package. Run `example.py` with your virtual environment’s Python from the extracted project directory. Pass an optional PPTX argument to use another presentation. Set `ASPOSE_LICENSE_PATH` to an authorized license file for full text. Evaluation mode can truncate text in the report. Before each run, start in a fresh directory or empty `output`. The program refuses to reuse a nonempty output folder.

```python
import argparse
import csv
import json
import os
from pathlib import Path

import aspose.slides as slides


def walk(shapes):
    for shape in shapes:
        if isinstance(shape, slides.GroupShape):
            yield from walk(shape.shapes)
        else:
            yield shape


def table_cells(table):
    physical = {}
    for row in table.rows:
        for cell in row:
            top, left = cell.first_row_index + 1, cell.first_column_index + 1
            height, width = cell.row_span, cell.col_span
            physical[(top, left)] = {"row": top, "column": left, "text": cell.text_frame.text or "",
                                     "row_span": height, "column_span": width, "covered_by": None}
            for r in range(top, top + height):
                for c in range(left, left + width):
                    if (r, c) != (top, left):
                        physical[(r, c)] = {"row": r, "column": c, "text": None,
                                            "row_span": None, "column_span": None, "covered_by": [top, left]}
    return [physical[position] for position in sorted(physical)]


def main():
    parser = argparse.ArgumentParser(description="Extract editable tables as JSON and CSV.")
    parser.add_argument("input", nargs="?", type=Path, default=Path("fixtures/extraction.pptx"))
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input PPTX does not exist: {args.input}")
    output = Path("output")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        parser.error("Use a fresh directory or empty the output folder before running the example.")

    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)

    tables = []
    with slides.Presentation(str(args.input)) as deck:
        for number, slide in enumerate(deck.slides, 1):
            for shape in walk(slide.shapes):
                if isinstance(shape, slides.Table):
                    tables.append({"slide": number, "shape": shape.name, "shape_id": shape.office_interop_shape_id,
                                   "rows": len(shape.rows), "columns": len(shape.columns), "cells": table_cells(shape)})

    truncated = any("evaluation version limitation" in (cell["text"] or "")
                    for table in tables for cell in table["cells"])
    output.mkdir(exist_ok=True)
    report = {"presentation": args.input.name, "evaluation_text_truncated": truncated, "tables": tables}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    with (output / "tables.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["slide", "shape_id", "shape", "row", "column", "text",
                         "row_span", "column_span", "anchor_row", "anchor_column"])
        for table in tables:
            for cell in table["cells"]:
                anchor = cell["covered_by"] or ["", ""]
                writer.writerow([table["slide"], table["shape_id"], table["shape"], cell["row"], cell["column"],
                                 cell["text"], cell["row_span"], cell["column_span"], *anchor])


if __name__ == "__main__":
    main()
```

## Expected results

The example finds a grouped table and writes nine positions in row-major order. Position numbers start at one. A merged cell stores its text and spans at its top-left position. A covered position has a JSON `null` text value and a `covered_by` coordinate. In CSV, `anchor_row` and `anchor_column` distinguish a covered position from an ordinary blank cell. CSV quotes commas and quotation marks, and values such as `02` are emitted as text. Choose text column types in spreadsheet software to preserve leading zeros.

The report is saved as `output/report.json`. Read more in the [Python developer guide](/slides/python-net/manage-table/).
