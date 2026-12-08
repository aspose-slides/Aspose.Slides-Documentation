---
title: "Fill a Presentation Template"
type: docs
weight: 10
url: /python-net/examples/templates-data/fill-placeholders/
description: "Fill named text shapes from a JSON record while keeping the template’s formatting."
---

Fill named text shapes from a JSON record while keeping the template’s formatting.

## Download and run

[Download the example](example.zip) and extract it. The required files are `fixtures/template.pptx`, `fixtures/customer.json`.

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

The required `customer` must be a nonempty string. Omit `note` to use “No additional notes”. The template splits `{{customer}}` across two formatted runs. Replace it in the existing text frame, then check the resulting paragraph bounds before saving.

```python
import json
import os
from pathlib import Path
import sys

import aspose.slides as slides


def text_shape(slide, name):
    shapes = [shape for shape in slide.shapes if shape.name == name]
    if len(shapes) != 1 or not isinstance(shapes[0], slides.AutoShape):
        raise SystemExit(f"Expected exactly one text shape named {name!r}.")
    return shapes[0]


def create_output(folder):
    try:
        folder.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

record_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("fixtures/customer.json")
record = json.loads(record_path.read_text(encoding="utf-8"))
if not isinstance(record, dict) or not isinstance(record.get("customer"), str) or not record["customer"].strip():
    raise SystemExit("Provide a nonempty string for customer.")
note = record.get("note", "No additional notes")
if not isinstance(note, str):
    raise SystemExit("The optional note must be a string.")

source = Path("fixtures/template.pptx")
output = Path("output")
result = output / "filled.pptx"
search = slides.TextSearchOptions()
search.case_sensitive = True
with slides.Presentation(str(source)) as deck:
    slide = deck.slides[0]
    for name, marker, replacement in (
        ("Customer", "{{customer}}", record["customer"]),
        ("Note", "{{note}}", note),
    ):
        shape = text_shape(slide, name)
        frame = shape.text_frame
        current = frame.text
        if "evaluation version limitation" in current:
            create_output(output)
            report = {"evaluation_marker_present": True, "template_text_truncated": True}
            (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            print("Evaluation truncated the template text. Set ASPOSE_LICENSE_PATH to fill the template.")
            raise SystemExit(0)
        if current.count(marker) != 1:
            raise SystemExit(f"Expected one marker {marker} in {name}.")
        parts = frame.paragraphs[0].portions
        if name == "Customer":
            spans_runs = all(marker not in part.text for part in parts)
        frame.replace_text(marker, replacement, search, None)
        if marker in frame.text:
            raise SystemExit(f"Marker {marker} remains in {name}.")
        for paragraph in frame.paragraphs:
            bounds = paragraph.get_rect()
            if (bounds.x < 0 or bounds.y < 0 or bounds.x + bounds.width > shape.width
                    or bounds.y + bounds.height > shape.height):
                raise SystemExit(f"Text in {name} does not fit. Shorten the value or enlarge the shape.")
    create_output(output)
    deck.save(str(result), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(result)) as deck:
    slide = deck.slides[0]
    customer = text_shape(slide, "Customer").text_frame
    styles = [part.portion_format.font_bold.name for part in customer.paragraphs[0].portions if part.text]
    size = deck.slide_size.size
    with slide.get_image(480 / size.width, 270 / size.height) as image:
        image.save(str(output / "preview.png"), slides.ImageFormat.PNG)
    report = {
        "customer": customer.text,
        "note": text_shape(slide, "Note").text_frame.text,
        "marker_spanned_runs": spans_runs,
        "customer_run_styles": styles,
        "evaluation_marker_present": "evaluation version limitation" in text_shape(slide, "Brand").text_frame.text,
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(result)
```

## Expected results

`output/filled.pptx` says “Prepared for Café Nord” in licensed mode. The original label and the customer name keep their regular and bold styles. Open `output/preview.png` to inspect the fit.

A duplicate shape name, missing required data, or text that overflows stops the example before it saves. When evaluation mode hides part of the template text, the example writes a diagnostic to `output/report.json` and skips the presentation. Rename `output` or use a new extracted folder before running again. To try another record, append its path to your platform’s `example.py` command.

See also [Replace text](/slides/python-net/search-and-replace-text/), [Measure paragraph bounds](/slides/python-net/paragraph-bounds/).
