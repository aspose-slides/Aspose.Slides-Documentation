---
title: "Create, Open, and Save Presentations"
type: docs
weight: 10
url: /python-net/examples/presentations/create-open-save/
description: "Create a one-slide deck, edit the saved deck in a new session, and preserve the original."
---

Create a one-slide deck, edit the saved deck in a new session, and preserve the original.

## Download and run

[Download the complete example](example.zip) and extract it. The program creates its own input.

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

Each `with` block releases the presentation before the next operation. Save to a new path when you need to keep the initial version.

```python
from hashlib import sha256
import json
import os
from pathlib import Path

import aspose.slides as slides


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

output = Path("output")
output.mkdir(exist_ok=True)
original = output / "created.pptx"
edited = output / "edited.pptx"
with slides.Presentation() as deck:
    title = deck.slides[0].shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 48, 48, 500, 90)
    title.name = "Review title"
    title.add_text_frame("Quarterly review: draft")
    deck.save(str(original), slides.export.SaveFormat.PPTX)

before = sha256(original.read_bytes()).hexdigest()
with slides.Presentation(str(original)) as deck:
    title = next(shape for shape in deck.slides[0].shapes if shape.name == "Review title")
    original_title = title.text_frame.text
    title.text_frame.text = "Quarterly review: ready"
    deck.save(str(edited), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(edited)) as deck:
    titles = [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
              if shape.name == "Review title"]
    report = {
        "slide_count": len(deck.slides),
        "original_title": original_title,
        "titles": titles,
        "input_unchanged": sha256(original.read_bytes()).hexdigest() == before,
        "evaluation_marker_present": any("evaluation version limitation" in text for text in titles),
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(edited)
```

## Expected results

Open `output/created.pptx` and `output/edited.pptx`. With a license, the edited deck has one slide titled “Quarterly review: ready”. The report records the initial title and whether the original bytes were preserved.

See also [Create presentations](/slides/python-net/create-presentation/), [Save presentations](/slides/python-net/save-presentation/).
