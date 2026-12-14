---
title: "Populate Charts from Data"
type: docs
weight: 30
url: /python-net/examples/templates-data/populate-charts/
description: "Populate an editable column chart and its embedded workbook from synthetic JSON data."
---

Populate an editable column chart and its embedded workbook from synthetic JSON data.

## Download and run

[Download the example](example.zip) and extract it. The required files are `fixtures/template.pptx`, `fixtures/sales.json`.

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

Use two category names and two numbers per series in the supplied schema. Store the category labels, series names, and values in the chart’s worksheet. Build the chart from those cell references so its data remains editable.

```python
import json
from math import isfinite
import os
from pathlib import Path
import sys

import aspose.slides as slides
import aspose.slides.charts as charts


def sales_chart(slide):
    matches = [shape for shape in slide.shapes if shape.name == "Sales chart"]
    if len(matches) != 1 or not isinstance(matches[0], charts.Chart):
        raise SystemExit("Expected exactly one chart named Sales chart.")
    return matches[0]


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)
record_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("fixtures/sales.json")
record = json.loads(record_path.read_text(encoding="utf-8"))
categories = record.get("categories") if isinstance(record, dict) else None
if (not isinstance(categories, list) or len(categories) != 2
        or not all(isinstance(label, str) and label.strip() for label in categories)
        or categories[0] == categories[1]):
    raise SystemExit("Provide two distinct nonempty category names.")
series = record.get("series")
if not isinstance(series, dict) or not series:
    raise SystemExit("Provide series as an object mapping names to numeric values.")
for name, values in series.items():
    if (not name.strip() or not isinstance(values, list) or len(values) != 2
            or not all(type(value) in (int, float) and isfinite(value) for value in values)):
        raise SystemExit("Each series must have a name and two numeric values.")

source = Path("fixtures/template.pptx")
output = Path("output")
result = output / "sales-chart.pptx"
with slides.Presentation(str(source)) as deck:
    chart = sales_chart(deck.slides[0])
    data = chart.chart_data
    data.series.clear()
    data.categories.clear()
    data.categories.use_cells = True
    workbook = data.chart_data_workbook
    workbook.clear(0)
    for row, label in enumerate(categories, 1):
        data.categories.add(workbook.get_cell(0, row, 0, label))
    for column, (name, values) in enumerate(series.items(), 1):
        item = data.series.add(workbook.get_cell(0, 0, column, name), charts.ChartType.CLUSTERED_COLUMN)
        for row, value in enumerate(values, 1):
            item.data_points.add_data_point_for_bar_series(workbook.get_cell(0, row, column, value))
    output.mkdir(exist_ok=True)
    deck.save(str(result), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(result)) as deck:
    slide = deck.slides[0]
    data = sales_chart(slide).chart_data
    workbook = data.chart_data_workbook
    report = {
        "categories": [category.as_cell.value for category in data.categories],
        "series": {item.name.as_cells[0].value: [float(pt.value.as_cell.value) for pt in item.data_points]
                   for item in data.series},
        "workbook": [[workbook.get_cell(0, row, col).value for col in range(1 + len(data.series))]
                     for row in range(1 + len(data.categories))],
        "evaluation_marker_present": "evaluation version limitation" in
        next(shape for shape in slide.shapes if shape.name == "Brand").text_frame.text,
    }
    size = deck.slide_size.size
    with slide.get_image(480 / size.width, 270 / size.height) as image:
        image.save(str(output / "preview.png"), slides.ImageFormat.PNG)
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(result)
```

## Expected results

Open `output/sales-chart.pptx` and edit the chart data to see East and West and the Units and Plan series. The report reads the categories, plotted values, and workbook cells back from the saved deck. The PNG shows the chart as rendered.

The example replaces the sample chart data on worksheet 0. To use another record, append its path to your platform’s `example.py` command. Use the same schema.

See also [Work with chart workbooks](/slides/python-net/manage-chart-workbook-data/), [Manage chart series](/slides/python-net/chart-series/).
