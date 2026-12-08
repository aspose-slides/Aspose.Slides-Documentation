---
title: "Export Notes and Handouts"
type: docs
weight: 17
url: /python-net/examples/conversion-rendering/notes-handouts/
description: "Export a PDF with full speaker notes and a separate PDF handout with two slide thumbnails per page."
---

Export a PDF with full speaker notes and a separate PDF handout with two slide thumbnails per page.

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
    layout = slides.export.NotesCommentsLayoutingOptions()
    layout.notes_position = slides.export.NotesPositions.BOTTOM_FULL
    notes = slides.export.PdfOptions()
    notes.slides_layout_options = layout
    presentation.save(str(output / 'speaker-notes.pdf'), slides.export.SaveFormat.PDF, notes)

    layout = slides.export.HandoutLayoutingOptions()
    layout.handout = slides.export.HandoutType.HANDOUTS2
    layout.print_slide_numbers = True
    handouts = slides.export.PdfOptions()
    handouts.slides_layout_options = layout
    presentation.save(str(output / 'two-per-page.pdf'), slides.export.SaveFormat.PDF, handouts)

report['notes_pages'] = len(PdfReader(output / 'speaker-notes.pdf', strict=True).pages)
report['handout_pages'] = len(PdfReader(output / 'two-per-page.pdf', strict=True).pages)

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Look for “Check the field map.” in `speaker-notes.pdf`. The first handout page has the overview and measurements slides. The second page has just the summary slide. Hidden slide 2 is excluded.

`BOTTOM_FULL` can continue long notes onto another page. Handout presets control slide order, capacity, and where empty space remains on the last page.

See also [PDF with notes](/slides/python-net/convert-powerpoint-to-pdf-with-notes/), [Handout mode](/slides/python-net/convert-powerpoint-in-handout-mode/).
