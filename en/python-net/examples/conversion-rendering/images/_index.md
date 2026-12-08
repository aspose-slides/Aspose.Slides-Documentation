---
title: "Render Slides as Images"
type: docs
weight: 15
url: /python-net/examples/conversion-rendering/images/
description: "Render visible slides as 640 × 360 PNG and JPEG images and fit each thumbnail inside a 160 × 160 box."
---

Render visible slides as 640 × 360 PNG and JPEG images and fit each thumbnail inside a 160 × 160 box.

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
from PIL import Image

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
    for index, slide in enumerate(presentation.slides, start=1):
        if slide.hidden:
            continue
        with slide.get_image(slides.Size(640, 360)) as image:
            image.save(str(output / f'slide-{index}.png'), slides.ImageFormat.PNG)
            image.save(str(output / f'slide-{index}.jpg'), slides.ImageFormat.JPEG)

        # Fit the rendered preview inside a square without cropping or stretching it.
        slide_size = presentation.slide_size.size
        scale = min(160 / slide_size.width, 160 / slide_size.height)
        with slide.get_image(scale, scale) as preview:
            preview.save(str(output / f'thumbnail-{index}.png'), slides.ImageFormat.PNG)

report['images'] = {}
for path in sorted(output.glob('*')):
    if path.suffix in {'.png', '.jpg'}:
        with Image.open(path) as image:
            image.load()
            report['images'][path.name] = list(image.size)

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open the files for slides 1, 3, and 4. The thumbnails are 160 × 90 because the source is widescreen. The report lists the decoded dimensions of every image.

The 640 × 360 target matches this deck’s shape. The thumbnail uses one scale for both axes to preserve aspect ratio without cropping. Check font substitutions if text wraps differently on your own deck.

See also [Convert slides to images](/slides/python-net/convert-slide/), [Image processing API](/slides/python-net/modern-api/).
