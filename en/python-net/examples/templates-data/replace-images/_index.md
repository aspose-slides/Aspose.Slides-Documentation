---
title: "Replace Template Images"
type: docs
weight: 20
url: /python-net/examples/templates-data/replace-images/
description: "Fit portrait and landscape images into a named picture frame at its original position and size."
---

Fit portrait and landscape images into a named picture frame at its original position and size.

## Download and run

[Download the example](example.zip) and extract it. The required files are `fixtures/template.pptx`, `fixtures/portrait.png`, `fixtures/landscape.png`.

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

To contain a picture, inset the fill so the entire image remains visible and retains its aspect ratio. To crop a picture to fill the frame, remove equal portions from the sides or from the top and bottom. The example opens the original template separately for each fit.

```python
import json
import os
from pathlib import Path

import aspose.slides as slides


def feature_frame(slide):
    matches = [shape for shape in slide.shapes if shape.name == "Feature image"]
    if len(matches) != 1 or not isinstance(matches[0], slides.PictureFrame):
        raise SystemExit("Expected exactly one picture frame named Feature image.")
    return matches[0]


def geometry(frame):
    return [frame.x, frame.y, frame.width, frame.height]


def replace(deck, frame, image_path, fit):
    style = frame.picture_format
    with slides.Images.from_file(str(image_path)) as picture:
        image_aspect = picture.width / picture.height
        style.picture.image = deck.images.add_image(picture)
    frame_aspect = frame.width / frame.height
    ratio = image_aspect / frame_aspect
    # Begin with neither source crop nor destination inset.
    crop_x = crop_y = inset_x = inset_y = 0
    if fit == "contain":
        inset_x = 50 * max(0, 1 - ratio)
        inset_y = 50 * max(0, 1 - 1 / ratio)
    else:
        crop_x = 50 * max(0, 1 - 1 / ratio)
        crop_y = 50 * max(0, 1 - ratio)
    style.crop_left = style.crop_right = crop_x
    style.crop_top = style.crop_bottom = crop_y
    style.stretch_offset_left = style.stretch_offset_right = inset_x
    style.stretch_offset_top = style.stretch_offset_bottom = inset_y


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)
source = Path("fixtures/template.pptx")
output = Path("output")
output.mkdir(exist_ok=True)
checks = {}
for mode, name in (("contain", "portrait.png"), ("crop", "landscape.png")):
    result = output / f"{mode}.pptx"
    with slides.Presentation(str(source)) as deck:
        frame = feature_frame(deck.slides[0])
        before = geometry(frame)
        replace(deck, frame, Path("fixtures") / name, mode)
        deck.save(str(result), slides.export.SaveFormat.PPTX)
    with slides.Presentation(str(result)) as deck:
        slide = deck.slides[0]
        saved = feature_frame(slide)
        style = saved.picture_format
        size = deck.slide_size.size
        with slide.get_image(480 / size.width, 270 / size.height) as image:
            image.save(str(output / f"{mode}.png"), slides.ImageFormat.PNG)
        brand = next(shape for shape in slide.shapes if shape.name == "Brand").text_frame.text
        checks[mode] = {
            "geometry_unchanged": geometry(saved) == before,
            "geometry": geometry(saved),
            "crop": [round(style.crop_left, 2), round(style.crop_top, 2)],
            "inset": [round(style.stretch_offset_left, 2), round(style.stretch_offset_top, 2)],
        }
checks["evaluation_marker_present"] = "evaluation version limitation" in brand
(output / "report.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
print(output / "contain.pptx", output / "crop.pptx", sep="\n")
```

## Expected results

`output/contain.pptx` shows the whole portrait with empty space to either side. `output/crop.pptx` fills the rectangle with the centered landscape. Compare the two PNGs and the saved geometry in the report.

The crop changes the visible area. The full replacement image remains embedded in the presentation.

See also [Manage picture frames](/slides/python-net/picture-frame/), [Work with images](/slides/python-net/image/).
