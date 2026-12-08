---
title: "Export Presentations to PDF"
type: docs
weight: 11
url: /python-net/examples/conversion-rendering/pdf/
description: "Export the visible slides, include hidden slides when needed, and export slides 3 and 1 in that order at two quality settings."
---

Export the visible slides, include hidden slides when needed, and export slides 3 and 1 in that order at two quality settings.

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
from pypdf import PdfReader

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
    presentation.save(str(output / 'visible.pdf'), slides.export.SaveFormat.PDF)

    all_slides = slides.export.PdfOptions()
    all_slides.show_hidden_slides = True
    presentation.save(str(output / 'including-hidden.pdf'), slides.export.SaveFormat.PDF, all_slides)

    compact = slides.export.PdfOptions()
    compact.jpeg_quality = 35
    compact.sufficient_resolution = 90
    compact.text_compression = slides.export.PdfTextCompression.FLATE
    presentation.save(str(output / 'selected-compact.pdf'), [3, 1], slides.export.SaveFormat.PDF, compact)

    detailed = slides.export.PdfOptions()
    detailed.jpeg_quality = 95
    detailed.sufficient_resolution = 300
    detailed.text_compression = slides.export.PdfTextCompression.NONE
    presentation.save(str(output / 'selected-detail.pdf'), [3, 1], slides.export.SaveFormat.PDF, detailed)

report['pages'] = {}
for pdf in sorted(output.glob('*.pdf')):
    reader = PdfReader(pdf, strict=True)
    report['pages'][pdf.stem] = [page.extract_text().splitlines()[0] for page in reader.pages]

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `visible.pdf` for three pages and `including-hidden.pdf` for all four. Compare `selected-compact.pdf` with `selected-detail.pdf` at high zoom, especially the landscape image. The report lists the page titles in export order.

Slide numbers in the selection start at 1. JPEG quality and sufficient resolution affect raster images. Text compression affects PDF streams and does not change slide layout. File size depends on the source images and fonts.

See also [PowerPoint to PDF](/slides/python-net/convert-powerpoint-to-pdf/).
