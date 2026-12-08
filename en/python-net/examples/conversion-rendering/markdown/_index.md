---
title: "Export Presentations to Markdown"
type: docs
weight: 14
url: /python-net/examples/conversion-rendering/markdown/
description: "Extract slide text, lists, tables, and pictures to GitHub Flavored Markdown with a predictable image folder."
---

Extract slide text, lists, tables, and pictures to GitHub Flavored Markdown with a predictable image folder.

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
    for index in reversed(range(len(presentation.slides))):
        if presentation.slides[index].hidden:
            presentation.slides.remove_at(index)
    options = slides.export.MarkdownSaveOptions()
    options.export_type = slides.export.MarkdownExportType.SEQUENTIAL
    options.flavor = slides.export.Flavor.GITHUB
    options.base_path = str(output)
    options.images_save_folder_name = 'assets'
    presentation.save(str(output / 'atlas.md'), slides.export.SaveFormat.MD, options)

report['image_count'] = sum(path.is_file() for path in (output / 'assets').glob('*'))

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `atlas.md` in a Markdown viewer that supports tables. Find the two river-survey list items and the North and South sample counts. Keep `assets/` beside the Markdown file so its relative image links work.

The example removes hidden slides from the in-memory copy before exporting. Complex charts and images can become picture assets, and slide animations and positioning do not carry over.

See also [Markdown export](/slides/python-net/convert-powerpoint-to-markdown/).
