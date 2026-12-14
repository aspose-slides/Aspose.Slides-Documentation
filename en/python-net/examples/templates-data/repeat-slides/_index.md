---
title: "Repeat a Template Slide for Each Record"
type: docs
weight: 50
url: /python-net/examples/templates-data/repeat-slides/
description: "Create one editable slide for each JSON record using a single designed template slide."
---

Create one editable slide for each JSON record using a single designed template slide.

## Download and run

[Download the example](example.zip) and extract it. The required files are `fixtures/template.pptx`, `fixtures/records.json`, `fixtures/portrait.png`, `fixtures/landscape.png`.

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

Clone the same template for every record. Set the customer name, fit the image into the clone’s picture frame, and edit the values in the clone’s chart workbook. Remove the template slide after adding the clones.

```python
from hashlib import sha256
import json
from math import isfinite
import os
from pathlib import Path
import sys

import aspose.slides as slides
import aspose.slides.charts as charts


def find(slide, name, shape_type):
    matches = [shape for shape in slide.shapes if shape.name == name]
    if len(matches) != 1 or not isinstance(matches[0], shape_type):
        raise SystemExit(f"Expected exactly one {shape_type.__name__} named {name}.")
    return matches[0]


record_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("fixtures/records.json")
records = json.loads(record_path.read_text(encoding="utf-8"))
if not isinstance(records, list) or not records:
    raise SystemExit("Provide at least one record in a JSON array.")
for index, record in enumerate(records, 1):
    if not isinstance(record, dict) or not isinstance(record.get("customer"), str) or not record["customer"].strip():
        raise SystemExit(f"Record {index} needs a nonempty customer name.")
    if record.get("image") not in ("portrait.png", "landscape.png"):
        raise SystemExit(f"Record {index} must name one of the supplied images.")
    values = record.get("units")
    if (not isinstance(values, list) or len(values) != 2
            or not all(type(value) in (int, float) and isfinite(value) for value in values)):
        raise SystemExit(f"Record {index} needs two numeric unit values.")

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)
source = Path("fixtures/template.pptx")
output = Path("output")
result = output / "customers.pptx"
with slides.Presentation(str(source)) as deck:
    template = deck.slides[0]
    for record in records:
        slide = deck.slides.add_clone(template)
        name = find(slide, "Customer", slides.AutoShape).text_frame
        name.replace_text("{{customer}}", record["customer"], slides.TextSearchOptions(), None)
        frame = find(slide, "Feature image", slides.PictureFrame)
        image_data = (Path("fixtures") / record["image"]).read_bytes()
        image = deck.images.add_image(image_data)
        picture = frame.picture_format
        picture.picture.image = image
        ratio = (image.width / image.height) / (frame.width / frame.height)
        picture.stretch_offset_left = picture.stretch_offset_right = 50 * max(0, 1 - ratio)
        picture.stretch_offset_top = picture.stretch_offset_bottom = 50 * max(0, 1 - 1 / ratio)
        chart = find(slide, "Sales chart", charts.Chart)
        points = chart.chart_data.series[0].data_points
        for index, value in enumerate(record["units"]):
            points[index].value.as_cell.value = value
    deck.slides.remove(template)
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None
    deck.save(str(result), slides.export.SaveFormat.PPTX)

names, values, images, markers = [], [], [], []
with slides.Presentation(str(result)) as deck:
    size = deck.slide_size.size
    for index, slide in enumerate(deck.slides, 1):
        names.append(find(slide, "Customer", slides.AutoShape).text_frame.text)
        frame = find(slide, "Feature image", slides.PictureFrame)
        images.append(sha256(bytes(frame.picture_format.picture.image.binary_data)).hexdigest())
        data = find(slide, "Sales chart", charts.Chart).chart_data
        values.append([float(pt.value.as_cell.value) for pt in data.series[0].data_points])
        markers.append("evaluation version limitation" in find(slide, "Brand", slides.AutoShape).text_frame.text)
        with slide.get_image(480 / size.width, 270 / size.height) as image:
            image.save(str(output / f"slide-{index}.png"), slides.ImageFormat.PNG)
report = {"names": names, "values": values, "slide_count": len(names), "distinct_images": len(set(images)),
          "image_hashes": images, "evaluation_marker_present": any(markers)}
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(result)
```

## Expected results

`output/customers.pptx` contains Café Nord followed by Pine Works. The report reads each slide’s name, chart values, and image identity back from the saved copy. The PNGs show both populated designs.

Use at least one record, an image from the supplied fixtures, and two numeric values per record. Rename `output` or use a new extracted folder before running again. To use different records, append the JSON file path to your platform’s `example.py` command.

See also [Clone slides](/slides/python-net/clone-slides/), [Update chart workbook data](/slides/python-net/manage-chart-workbook-data/), [Replace a picture](/slides/python-net/picture-frame/).
