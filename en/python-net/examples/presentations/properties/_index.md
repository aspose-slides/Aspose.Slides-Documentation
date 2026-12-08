---
title: "Read and Update Presentation Properties"
type: docs
weight: 50
url: /python-net/examples/presentations/properties/
description: "Inspect the file format and original title, then add typed metadata to a separate copy."
---

Inspect the file format and original title, then add typed metadata to a separate copy.

## Download and run

[Download the complete example](example.zip) and extract it. Keep `fixtures/north.pptx` in the project directory. The ZIP includes these inputs.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running the example. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed code, save it as `example.py` in that same folder.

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

`PresentationFactory` reads the original title and detected format without loading the full deck. Open the deck to set its new title and four custom values. Read the saved PPTX’s custom property part to verify the persisted values and their types.

```python
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import aspose.slides as slides


def read_custom_properties(path):
    """Read the persisted values and types from this PPTX package."""
    with ZipFile(path) as package:
        root = ElementTree.fromstring(package.read("docProps/custom.xml"))
    values, types = {}, {}
    for prop in root:
        name = prop.attrib["name"]
        node = prop[0]
        kind = node.tag.rsplit("}", 1)[-1]
        value = node.text
        if kind == "i4":
            value = int(value)
        elif kind == "bool":
            value = value == "true"
        values[name], types[name] = value, kind
    return values, types


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/north.pptx")
before = sha256(source.read_bytes()).hexdigest()
info = slides.PresentationFactory.instance.get_presentation_info(str(source))
original_title = info.read_document_properties().title

output = Path("output")
output.mkdir(exist_ok=True)
updated = output / "updated.pptx"
with slides.Presentation(str(source)) as deck:
    properties = deck.document_properties
    properties.title = "North updated"
    properties.set_custom_property_value("Audience", "Training")
    properties.set_custom_property_value("Revision", 3)
    properties.set_custom_property_value("Approved", True)
    # This date-only field is stored at midnight in the PPTX package.
    properties.set_custom_property_value("Review date", datetime(2026, 2, 3))
    deck.save(str(updated), slides.export.SaveFormat.PPTX)

custom, custom_types = read_custom_properties(updated)
with slides.Presentation(str(updated)) as deck:
    titles = [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
              if shape.name == "Example title"]
    report = {
        "source_format": info.load_format.name,
        "original_title": original_title,
        "title": deck.document_properties.title,
        "subject": deck.document_properties.subject,
        "custom": custom,
        "custom_types": custom_types,
        "titles": titles,
        "input_unchanged": sha256(source.read_bytes()).hexdigest() == before,
        "evaluation_marker_present": any("evaluation version limitation" in text for text in titles),
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(f"Updated {original_title!r} in {updated}.")
```

## Expected results

Open `output/updated.pptx`. The report shows the updated title, retained subject and fixture ID, plus the saved string, integer, Boolean, and UTC date. The slide content stays intact in licensed output.

The property verification reads the PPTX package. The SDK controls which built-in metadata fields are editable, including restrictions on application and producer fields.

See also [Inspect presentation files](/slides/python-net/examine-presentation/), [Manage presentation properties](/slides/python-net/presentation-properties/).
