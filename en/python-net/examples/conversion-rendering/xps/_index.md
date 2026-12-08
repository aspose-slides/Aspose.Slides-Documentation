---
title: "Export Presentations to XPS"
type: docs
weight: 20
url: /python-net/examples/conversion-rendering/xps/
description: "Export a fixed-layout XPS document with one framed page per visible slide."
---

Export a fixed-layout XPS document with one framed page per visible slide.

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
from zipfile import ZipFile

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
    options = slides.export.XpsOptions()
    options.show_hidden_slides = False
    options.draw_slides_frame = True
    presentation.save(str(output / 'atlas.xps'), slides.export.SaveFormat.XPS, options)

with ZipFile(output / 'atlas.xps') as package:
    report['fixed_pages'] = sum(name.lower().endswith('.fpage') for name in package.namelist())

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `atlas.xps` in an XPS reader and check the three pages. The report counts fixed pages in the package. Slide 2 is hidden and excluded.

Your system may need a separate XPS reader to view the output. XPS is a fixed-layout format and does not preserve editable slide objects.

See also [PowerPoint to XPS](/slides/python-net/convert-powerpoint-to-xps/).
