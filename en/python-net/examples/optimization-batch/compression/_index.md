---
title: "Reduce Presentation Size"
type: docs
weight: 10
url: /python-net/examples/optimization-batch/compression/
description: "Reduce the size of a presentation by downsampling an oversized raster picture and choosing a PPTX compression level."
---

Reduce the size of a presentation by downsampling an oversized raster picture and choosing a PPTX compression level.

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

The fixture contains one deliberately oversized image. Use 150 DPI for this preview-sized picture and a ZIP compression level of 6 for the saved PPTX. A print-oriented deck may need higher image resolution.

```python
import json
import os
from pathlib import Path

import aspose.slides as slides


def image_on(slide):
    return next(shape for shape in slide.shapes if shape.name == "Texture").picture_format.picture.image


def preview(deck, target):
    size = deck.slide_size.size
    with deck.slides[0].get_image(480 / size.width, 270 / size.height) as image:
        image.save(str(target), slides.ImageFormat.PNG)


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/heavy-image.pptx")
output = Path("output")
try:
    output.mkdir()
except FileExistsError:
    raise SystemExit("Rename output or run from a new extracted folder.") from None
target = output / "compressed.pptx"

options = slides.export.PptxOptions()
options.compression_level = slides.export.CompressionLevel.LEVEL6
with slides.Presentation(str(source)) as deck:
    slide = deck.slides[0]
    original = image_on(slide)
    before_dimensions = [original.width, original.height]
    preview(deck, output / "before.png")
    picture = next(shape for shape in slide.shapes if shape.name == "Texture")
    picture.picture_format.compress_image(False, slides.export.PicturesCompression.DPI150)
    deck.save(str(target), slides.export.SaveFormat.PPTX, options)

with slides.Presentation(str(target)) as deck:
    preview(deck, output / "after.png")
    slide = deck.slides[0]
    saved = image_on(slide)
    after_dimensions = [saved.width, saved.height]
    brand = next(shape for shape in slide.shapes if shape.name == "Brand").text_frame.text
    report = {
        "slide_count": len(deck.slides),
        "before_bytes": source.stat().st_size,
        "after_bytes": target.stat().st_size,
        "smaller_file": target.stat().st_size < source.stat().st_size,
        "before_dimensions": before_dimensions,
        "after_dimensions": after_dimensions,
        "image_downsampled": saved.width < before_dimensions[0] and saved.height < before_dimensions[1],
        "evaluation_marker_present": "evaluation version limitation" in brand,
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(target)
```

## Expected results

Open `output/compressed.pptx`. The report compares original and saved file sizes and image dimensions. Inspect the before and after PNGs for changes in sharpness.

Results depend on the original image and how it is used. Pick a resolution for your output and compare the result before replacing a source file.

Rename `output` or start in a new extracted folder before running again.

See also [Compress picture frames](/slides/python-net/picture-frame/), [Choose PPTX save options](/slides/python-net/save-presentation/).
