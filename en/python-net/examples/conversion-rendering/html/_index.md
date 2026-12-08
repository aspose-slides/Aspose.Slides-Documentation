---
title: "Export Presentations to HTML"
type: docs
weight: 13
url: /python-net/examples/conversion-rendering/html/
description: "Export a responsive classic HTML page and an HTML5 slide view with separate CSS, JavaScript, and image assets."
---

Export a responsive classic HTML page and an HTML5 slide view with separate CSS, JavaScript, and image assets.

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
    classic = slides.export.HtmlOptions()
    controller = slides.export.ResponsiveHtmlController()
    classic.html_formatter = slides.export.HtmlFormatter.create_custom_formatter(controller)
    presentation.save(str(output / 'responsive.html'), slides.export.SaveFormat.HTML, classic)

    site = output / 'slide-view'
    site.mkdir(exist_ok=True)
    html5 = slides.export.Html5Options()
    html5.output_path = str(site)
    html5.embed_images = False
    html5.animate_shapes = True
    html5.animate_transitions = True
    presentation.save(str(site / 'index.html'), slides.export.SaveFormat.HTML5, html5)

report['asset_files'] = sorted(str(path.relative_to(site).as_posix())
                               for path in site.rglob('*') if path.is_file())

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `responsive.html` at desktop and narrow browser widths. Serve the output folder with `python -m http.server 8000 --bind 127.0.0.1`, then open `http://127.0.0.1:8000/slide-view/`. Keep all files under `slide-view/` together. The first slide includes a Fly In effect.

The HTML5 page loads jQuery and Anime.js from CDNs. Without access to those scripts, navigation and effects may not run. The example enables shape animations and slide transitions. Its HTML5 canvas uses a fixed size, so use the responsive classic output when narrow screens take priority.

See also [Classic HTML export](/slides/python-net/convert-powerpoint-to-html/), [HTML5 export](/slides/python-net/export-to-html5/).
