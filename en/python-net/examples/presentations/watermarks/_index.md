---
title: "Add Presentation Watermarks"
type: docs
weight: 60
url: /python-net/examples/presentations/watermarks/
description: "Add text or picture watermarks to every slide, and remove just the watermarks created by the example."
---

Add text or picture watermarks to every slide, and remove just the watermarks created by the example.

## Download and run

[Download the complete example](example.zip) and extract it. Keep `fixtures/north.pptx` and `fixtures/stamp.png` in the project directory. The ZIP includes these inputs.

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

Add a shape directly to each slide so the mark appears on each layout in the fixture. Store a tag on created shapes and use it for removal. The fixture includes original shapes with the same display name, so removing by name could delete unrelated content.

```python
from hashlib import sha256
import json
import os
from pathlib import Path

import aspose.slides as slides


TAG = "ASPOSE-SLIDES-EXAMPLE-WATERMARK"


def marker(shape):
    tags = shape.custom_data.tags
    index = tags.index_of_name(TAG)
    return tags.get_value_by_index(index) if index >= 0 else None


def shape_names(deck):
    return [[shape.name for shape in slide.shapes] for slide in deck.slides]


def inspect(path, kind, preview_index, preview_path):
    with slides.Presentation(str(path)) as deck:
        tags = [marker(shape) for slide in deck.slides for shape in slide.shapes]
        chosen = deck.slides[preview_index]
        size = deck.slide_size.size
        with chosen.get_image(480 / size.width, 270 / size.height) as image:
            image.save(str(preview_path), slides.ImageFormat.PNG)
        return tags.count(kind), chosen.layout_slide.name


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

source = Path("fixtures/north.pptx")
stamp = Path("fixtures/stamp.png")
hashes = {path: sha256(path.read_bytes()).hexdigest() for path in (source, stamp)}
output = Path("output")
output.mkdir(exist_ok=True)
text_file = output / "text-watermark.pptx"
image_file = output / "image-watermark.pptx"
cleaned_file = output / "cleaned.pptx"

with slides.Presentation(str(source)) as deck:
    original_names = shape_names(deck)
    x = deck.slide_size.size.width - 230
    for slide in deck.slides:
        label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 145, 190, 75)
        label.name = "Example watermark"
        label.fill_format.fill_type = slides.FillType.NO_FILL
        label.line_format.fill_format.fill_type = slides.FillType.NO_FILL
        portion = label.add_text_frame("DRAFT").paragraphs[0].portions[0].portion_format
        portion.font_height = 40
        portion.fill_format.fill_type = slides.FillType.SOLID
        portion.fill_format.solid_fill_color.color = slides.Color.from_argb(180, 140, 33, 72)
        label.rotation = -10
        label.custom_data.tags.add(TAG, "TEXT")
    deck.save(str(text_file), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(source)) as deck:
    picture = deck.images.add_image(stamp.read_bytes())
    x = deck.slide_size.size.width - 230
    for slide in deck.slides:
        frame = slide.shapes.add_picture_frame(slides.ShapeType.RECTANGLE, x, 155, 140, 70, picture)
        frame.name = "Example watermark"
        frame.custom_data.tags.add(TAG, "IMAGE")
    deck.save(str(image_file), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(text_file)) as deck:
    for slide in deck.slides:
        for shape in list(slide.shapes):
            if marker(shape) == "TEXT":
                slide.shapes.remove(shape)
    deck.save(str(cleaned_file), slides.export.SaveFormat.PPTX)

text_count, text_layout = inspect(text_file, "TEXT", 0, output / "text-preview.png")
image_count, image_layout = inspect(image_file, "IMAGE", 1, output / "image-preview.png")
with slides.Presentation(str(cleaned_file)) as deck:
    titles = [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
              if shape.name == "Example title"]
    report = {
        "text_markers": text_count,
        "image_markers": image_count,
        "cleaned_markers": sum(marker(shape) is not None for slide in deck.slides for shape in slide.shapes),
        "original_shapes_preserved": shape_names(deck) == original_names,
        "preview_layout_count": len({text_layout, image_layout}),
        "input_unchanged": all(sha256(path.read_bytes()).hexdigest() == expected
                               for path, expected in hashes.items()),
        "evaluation_marker_present": any("evaluation version limitation" in text for text in titles),
    }
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(text_file, image_file, cleaned_file, sep="\n")
```

## Expected results

Compare `output/text-watermark.pptx`, `output/image-watermark.pptx`, and `output/cleaned.pptx`. The two PNG previews show marks on different layouts. The report counts the tags and checks that the cleaned deck retains the original shapes.

A watermark is a visual label. Readers who can edit the presentation can remove it.

See also [Add a watermark](/slides/python-net/watermark/), [Tag shapes](/slides/python-net/managing-tags-and-custom-data/).
