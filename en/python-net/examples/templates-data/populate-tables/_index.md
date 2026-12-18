---
title: "Populate Tables from Data"
type: docs
weight: 40
url: /python-net/examples/templates-data/populate-tables/
description: "Read quoted UTF-8 CSV records into table rows while preserving the template header."
---

Read quoted UTF-8 CSV records into table rows while preserving the template header.

## Download and run

[Download the example](example.zip) and extract it. The required files are `fixtures/template.pptx`, `fixtures/sales.csv`.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running the example. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed code, save it as `example.py` in that folder.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe example.py
```

**Debian 12**

Install these native packages if needed.

```bash
sudo apt-get update
sudo apt-get install -y libgdiplus libicu72 libssl3 libfontconfig1 libfreetype6 libx11-6 libxext6 libxrender1 fonts-dejavu-core
```

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py
```

## Example

Read with Python’s CSV parser so a quoted customer name can contain a comma. Validate calendar dates in `YYYY-MM-DD` form and parse amounts with a decimal point. Clone the template’s data row for each record and remove the sample row when finished.

```python
import csv
from datetime import date
from decimal import Decimal
import json
import os
from pathlib import Path
import re
import sys

import aspose.slides as slides


FIELDS = ["Customer", "Closed on", "Amount"]


def sales_table(slide):
    matches = [shape for shape in slide.shapes if shape.name == "Sales table"]
    if len(matches) != 1 or not isinstance(matches[0], slides.Table):
        raise SystemExit("Expected exactly one table named Sales table.")
    return matches[0]


def header_style(table):
    return [(str(cell.cell_format.fill_format.solid_fill_color.color),
             cell.text_frame.paragraphs[0].portions[0].portion_format.font_bold.name)
            for cell in table.rows[0]]


record_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("fixtures/sales.csv")
records = []
with record_path.open(encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    if reader.fieldnames != FIELDS:
        raise SystemExit("Expected Customer, Closed on and Amount as the CSV headers.")
    for row in reader:
        if None in row or not all(row[key] and row[key].strip() for key in FIELDS):
            raise SystemExit(f"CSV line {reader.line_num} has a missing field or unexpected field.")
        closed_on, amount = row["Closed on"].strip(), row["Amount"].strip()
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", closed_on):
            raise SystemExit(f"CSV line {reader.line_num} needs a YYYY-MM-DD date.")
        try:
            closed_on = date.fromisoformat(closed_on).isoformat()
        except ValueError as error:
            raise SystemExit(f"CSV line {reader.line_num} has an invalid calendar date.") from error
        if not re.fullmatch(r"-?[0-9]+(?:\.[0-9]{1,2})?", amount):
            raise SystemExit(f"CSV line {reader.line_num} needs a dot-decimal amount with up to two decimal places.")
        records.append([row["Customer"].strip(), closed_on, f"{Decimal(amount):.2f}"])

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)
source = Path("fixtures/template.pptx")
output = Path("output")
result = output / "sales-table.pptx"
with slides.Presentation(str(source)) as deck:
    table = sales_table(deck.slides[0])
    original_header = header_style(table)
    for record in records:
        table.rows.add_clone(table.rows[1], False)
        row = table.rows[len(table.rows) - 1]
        for column, value in enumerate(record):
            row[column].text_frame.text = value
    table.rows.remove_at(1, False)
    output.mkdir(exist_ok=True)
    deck.save(str(result), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(result)) as deck:
    slide = deck.slides[0]
    table = sales_table(slide)
    brand = next(shape for shape in slide.shapes if shape.name == "Brand").text_frame.text
    report = {"rows": [[cell.text_frame.text for cell in row] for row in table.rows],
              "header_preserved": header_style(table) == original_header,
              "evaluation_marker_present": "evaluation version limitation" in brand}
    size = deck.slide_size.size
    with slide.get_image(480 / size.width, 270 / size.height) as image:
        image.save(str(output / "preview.png"), slides.ImageFormat.PNG)
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(result)
```

## Expected results

`output/sales-table.pptx` contains the header and two data rows in licensed mode. “Cedar, Ltd.” remains in one cell, “Café Nord” retains its accent, and both amounts have two decimal places. The report checks the retained header style.

A header-only CSV produces a header-only table. The example rejects a missing field, an invalid date, or a locale-formatted amount. To try your own CSV, append its path to your platform’s `example.py` command.

See also [Modify table rows and columns](/slides/python-net/modify-table-rows-and-columns/), [Format table rows and columns](/slides/python-net/format-table-rows-and-columns/), [Format PowerPoint table cells](/slides/python-net/format-table-cells/).
