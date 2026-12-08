---
title: "Merge Presentations"
type: docs
weight: 30
url: /python-net/examples/presentations/merge/
description: "Merge two full decks with their source designs, then import selected slides into a chosen destination layout."
---

Merge two full decks with their source designs, then import selected slides into a chosen destination layout.

## Download and run

[Download the complete example](example.zip) and extract it. Keep `fixtures/north.pptx` and `fixtures/south.pptx` in the project directory. The ZIP includes these inputs.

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

Use `add_clone(slide)` to bring over the source layout and master. Pass a layout from the destination presentation to apply that design instead. The first output drops the new presentation’s default slide after cloning. The second drops the template’s original slides after importing the selection.

```python
from hashlib import sha256
import json
import os
from pathlib import Path

import aspose.slides as slides


def inspect_presentation(path, preview_index, preview_path):
    with slides.Presentation(str(path)) as deck:
        titles = [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
                  if shape.name == "Example title"]
        master_colors = []
        for slide in deck.slides:
            background = slide.layout_slide.master_slide.background
            color = background.fill_format.solid_fill_color.color
            master_colors.append([color.r, color.g, color.b])
        layouts = [slide.layout_slide.name for slide in deck.slides]
        size = deck.slide_size.size
        with deck.slides[preview_index].get_image(480 / size.width, 270 / size.height) as image:
            image.save(str(preview_path), slides.ImageFormat.PNG)
        return titles, master_colors, layouts


license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    slides.License().set_license(license_path)

north_file = Path("fixtures/north.pptx")
south_file = Path("fixtures/south.pptx")
source_hashes = {path: sha256(path.read_bytes()).hexdigest() for path in (north_file, south_file)}
output = Path("output")
output.mkdir(exist_ok=True)
combined = output / "combined.pptx"
selected = output / "selected.pptx"

with slides.Presentation(str(north_file)) as north, slides.Presentation(str(south_file)) as south:
    with slides.Presentation() as merged:
        for deck in (north, south):
            for slide in deck.slides:
                merged.slides.add_clone(slide)
        merged.slides.remove_at(0)  # Remove the default slide after adding the clones.
        merged.save(str(combined), slides.export.SaveFormat.PPTX)

    with slides.Presentation(str(north_file)) as rebased:
        target = rebased.slides[0].layout_slide
        original_count = len(rebased.slides)
        for index in (2, 0):  # Third slide, then first slide.
            rebased.slides.add_clone(south.slides[index], target)
        for _ in range(original_count):
            rebased.slides.remove_at(0)
        rebased.save(str(selected), slides.export.SaveFormat.PPTX)

combined_titles, combined_colors, combined_layouts = inspect_presentation(
    combined, 3, output / "source-design.png"
)
selected_titles, selected_colors, selected_layouts = inspect_presentation(
    selected, 0, output / "destination-design.png"
)
report = {
    "combined_titles": combined_titles,
    "combined_colors": combined_colors,
    "combined_layouts": combined_layouts,
    "selected_titles": selected_titles,
    "selected_colors": selected_colors,
    "selected_layouts": selected_layouts,
    "input_unchanged": all(sha256(path.read_bytes()).hexdigest() == expected
                           for path, expected in source_hashes.items()),
    "evaluation_marker_present": any("evaluation version limitation" in text
                                     for text in combined_titles + selected_titles),
}
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(combined, selected, sep="\n")
```

## Expected results

`output/combined.pptx` has North 1–3 followed by South 1–3. `output/selected.pptx` has South 3 then South 1, both on the North layout. Compare the two PNG previews to see the orange source background and blue destination background.

Cloning slides alone leaves the source section structure behind. Verify slides with custom layouts when applying a new design.

See also [Merge presentations](/slides/python-net/merge-presentation/), [Work with slide layouts](/slides/python-net/slide-layout/).
