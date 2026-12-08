---
title: "Import PDF Pages into Slides"
type: docs
weight: 18
url: /python-net/examples/conversion-rendering/pdf-import/
description: "Import both pages of a PDF as slides, then reopen the PPTX and render two previews."
---

Import both pages of a PDF as slides, then reopen the PPTX and render two previews.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/atlas.pptx`, `fixtures/river-sites.pdf` and `fonts/` beside `example.py`. Use Python 3.12 and the native prerequisites in the [setup guide](/slides/python-net/examples/getting-started/). From the extracted folder, run the commands for your operating system.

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

with slides.Presentation() as imported:
    imported.slides.add_from_pdf(str(base / 'fixtures' / 'river-sites.pdf'))
    imported.slides.remove_at(0)  # Drop the blank slide created by Presentation().
    imported.save(str(output / 'river-sites.pptx'), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(output / 'river-sites.pptx')) as reopened:
    report['imported_slides'] = len(reopened.slides)
    report['editable_text'] = []
    for number, slide in enumerate(reopened.slides, start=1):
        report['editable_text'].append([shape.text_frame.text for shape in slide.shapes
                                        if isinstance(shape, slides.AutoShape) and shape.text_frame.text])
        with slide.get_image(slides.Size(576, 324)) as preview:
            preview.save(str(output / f'imported-{number}.png'), slides.ImageFormat.PNG)

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `river-sites.pptx` and compare `imported-1.png` and `imported-2.png` with the original PDF pages. The labels “River Site North” and “River Site South” remain editable in this input.

Import appends to the slide collection. The example removes the new deck’s default blank slide. The sample PDF embeds its font and has a simple layout. Check text wrapping and placement on your own pages, especially for missing fonts, scans, and complex layouts.

See also [Import PDF pages](/slides/python-net/import-presentation/).
