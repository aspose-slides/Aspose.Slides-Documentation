---
title: "Convert Presentation Formats"
type: docs
weight: 10
url: /python-net/examples/conversion-rendering/presentation-formats/
description: "Convert a PPTX deck to legacy PowerPoint PPT and OpenDocument ODP. Open each result and convert it back to PPTX."
---

Convert a PPTX deck to legacy PowerPoint PPT and OpenDocument ODP. Open each result and convert it back to PPTX.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/atlas.pptx` and `fonts/` beside `example.py`. Use Python 3.12 and the native prerequisites in the [setup guide](/slides/python-net/examples/getting-started/). From the extracted folder, run the commands for your operating system.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

Set `ASPOSE_LICENSE_PATH` to your own valid license for unrestricted output. Evaluation may truncate text and add watermarks. Move any previous `output/` folder aside before rerunning.

## **Complete Program**

```python
import json
import os
from pathlib import Path

import aspose.slides as slides

base = Path(__file__).resolve().parent
output = Path.cwd() / 'output'
if output.exists() and (not output.is_dir() or any(output.iterdir())):
    raise FileExistsError('Move the existing output aside or run in a clean folder.')
output.mkdir(exist_ok=True)

license_path = os.environ.get('ASPOSE_LICENSE_PATH')
if license_path:
    slides.License().set_license(license_path)
fonts = base / 'fonts'
if not (fonts / 'NotoSans-Regular.ttf').is_file():
    raise FileNotFoundError('Extract the supplied fonts folder beside example.py.')
slides.FontsLoader.load_external_fonts([str(fonts)])

with slides.Presentation(str(base / 'fixtures' / 'atlas.pptx')) as presentation:
    title = presentation.slides[0].shapes[0].text_frame.text
    report = {'input_title': title, 'evaluation_truncated': 'evaluation version limitation' in title}
    presentation.save(str(output / 'atlas.ppt'), slides.export.SaveFormat.PPT)
    presentation.save(str(output / 'atlas.odp'), slides.export.SaveFormat.ODP)

for extension in ('ppt', 'odp'):
    with slides.Presentation(str(output / f'atlas.{extension}')) as converted:
        converted.save(str(output / f'from-{extension}.pptx'), slides.export.SaveFormat.PPTX)

report['slides'] = {}
report['titles'] = {}
for filename in ('atlas.ppt', 'atlas.odp', 'from-ppt.pptx', 'from-odp.pptx'):
    with slides.Presentation(str(output / filename)) as reopened:
        report['slides'][filename] = len(reopened.slides)
        report['titles'][filename] = [slide.shapes[0].text_frame.text for slide in reopened.slides]
        if filename == 'from-odp.pptx':
            with reopened.slides[0].get_image(slides.Size(640, 360)) as image:
                image.save(str(output / 'roundtrip.png'), slides.ImageFormat.PNG)

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Compare `atlas.ppt`, `atlas.odp`, `from-ppt.pptx`, and `from-odp.pptx`. The report lists the reopened slide counts and titles. Check `roundtrip.png` for the first slide.

Basic slides and text can survive both round trips. Verify animations, charts, fonts, and complex objects in the target editor because PPT and ODP store them differently.

See also [Supported formats](/slides/python-net/supported-file-formats/), [Convert ODP to PPTX](/slides/python-net/convert-odp-to-pptx/).
