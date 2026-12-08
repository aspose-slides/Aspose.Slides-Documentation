---
title: "Export PDF/A and Tagged PDF"
type: docs
weight: 12
url: /python-net/examples/conversion-rendering/pdf-compliance/
description: "Export a PDF/A-1b archive and a separate tagged PDF for accessibility review."
---

Export a PDF/A-1b archive and a separate tagged PDF for accessibility review.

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
from io import BytesIO

import aspose.slides as slides
from pypdf import PdfReader, PdfWriter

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
    profiles = {'archive.pdf': slides.export.PdfCompliance.PDF_A1B,
                'tagged-review.pdf': slides.export.PdfCompliance.PDF_UA}
    for filename, profile in profiles.items():
        options = slides.export.PdfOptions()
        options.compliance = profile
        with BytesIO() as generated:
            presentation.save(generated, slides.export.SaveFormat.PDF, options)
            generated.seek(0)
            # Normalize the duplicate MarkInfo key emitted by this release on the fixture.
            raw = PdfReader(generated, strict=False)
            normalized = PdfWriter(clone_from=raw)
            normalized.pdf_header = raw.pdf_header
            with (output / filename).open('wb') as destination:
                normalized.write(destination)

document = PdfReader(output / 'tagged-review.pdf', strict=True)
catalog = document.root_object
structure = catalog.get('/StructTreeRoot')
report['tagged'] = bool(structure and catalog.get('/MarkInfo', {}).get('/Marked'))
report['archive_pages'] = len(PdfReader(output / 'archive.pdf', strict=True).pages)
report['tagged_pages'] = len(document.pages)

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Validate `archive.pdf` against PDF/A-1b in veraPDF. Open `tagged-review.pdf` in a tool with a tags pane and review the reading order, figure descriptions, and table headers. The report checks that the PDF has a marked structure tree.

On this fixture, the pinned exporter repeats the same `MarkInfo` entry in each PDF. The example rewrites the generated PDF with pypdf to remove the duplicate while retaining the PDF version and document structure. Before claiming accessibility, validate your own output and check reading order, meaningful alternative text, and screen-reader behavior.

See also [PDF export options](/slides/python-net/convert-powerpoint-to-pdf/), [Presentation accessibility](/slides/python-net/presentation-accessibility/).
