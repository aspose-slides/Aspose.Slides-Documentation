---
title: "Remove Unused Presentation Resources"
type: docs
weight: 20
url: /python-net/examples/optimization-batch/cleanup/
description: "Remove unused slide masters and layouts and check the resources in the saved presentation."
---

Remove unused slide masters and layouts and check the resources in the saved presentation.

## Download and run

[Download the example](example.zip) and extract it. Keep the supplied `fixtures/` folder beside the script.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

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

The fixture has an unused master with its own image. Remove unused layouts and masters with the low-code cleanup methods, then save and reopen the deck. In this fixture, saving drops the image that was referenced only by the removed master.

```python
from hashlib import sha256
import json
import os
from pathlib import Path
from zipfile import ZipFile

import aspose.slides as slides
from aspose.slides.lowcode import Compress


def inspect(deck, path, preview):
    with ZipFile(path) as package:
        media = sum(name.startswith("ppt/media/") and not name.endswith("/") for name in package.namelist())
    slide = deck.slides[0]
    picture = next(shape for shape in slide.shapes if shape.name == "Keep picture")
    picture_hash = sha256(bytes(picture.picture_format.picture.image.binary_data)).hexdigest()
    label = next(shape for shape in slide.shapes if shape.name == "Brand").text_frame.text
    size = deck.slide_size.size
    with slide.get_image(480 / size.width, 270 / size.height) as image:
        image.save(str(preview), slides.ImageFormat.PNG)
    counts = {"masters": len(deck.masters), "layouts": len(deck.layout_slides), "media": media}
    return counts, slide.layout_slide.name, picture_hash, label


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/unused-master.pptx")
output = Path("output")
try:
    output.mkdir()
except FileExistsError:
    raise SystemExit("Rename output or run from a new extracted folder.") from None
target = output / "cleaned.pptx"

with slides.Presentation(str(source)) as deck:
    before, layout, picture_hash, label = inspect(deck, source, output / "before.png")
    Compress.remove_unused_layout_slides(deck)
    Compress.remove_unused_master_slides(deck)
    deck.save(str(target), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(target)) as deck:
    after, saved_layout, saved_picture_hash, saved_label = inspect(deck, target, output / "after.png")
    report = {
        "before": before,
        "after": after,
        "slide_count": len(deck.slides),
        "layout_preserved": saved_layout == layout and deck.slides[0].layout_slide.master_slide is not None,
        "picture_preserved": saved_picture_hash == picture_hash,
        "label_preserved": label == saved_label,
        "evaluation_marker_present": "evaluation version limitation" in saved_label,
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(target)
```

## Expected results

The saved deck retains one master, its used layout, and the visible picture. The report counts media parts in the actual PPTX package and checks the surviving picture, layout, and slide text. Compare the two PNGs.

This cleanup follows the master and layout references. Inspect other media use before generalizing the reduction to a different presentation.

Rename `output` or start in a new extracted folder before running again.

See also [Use the cleanup APIs](/slides/python-net/low-code-presentation-operations/), [Remove Unused Master Slides](/slides/python-net/manage-slide-master-collections/#remove-unused-master-slides).
