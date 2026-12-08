---
title: "Export Slides to SVG"
type: docs
weight: 16
url: /python-net/examples/conversion-rendering/svg/
description: "Export only slide 1 as an SVG with outlined text and an embedded raster image."
---

Export only slide 1 as an SVG with outlined text and an embedded raster image.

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
from xml.etree import ElementTree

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
    chosen = presentation.slides[0]
    options = slides.export.SVGOptions()
    options.vectorize_text = True
    with (output / 'atlas-slide-1.svg').open('wb') as stream:
        chosen.write_as_svg(stream, options)

svg = ElementTree.parse(output / 'atlas-slide-1.svg').getroot()
ns = {'svg': 'http://www.w3.org/2000/svg'}
references = [element.get('{http://www.w3.org/1999/xlink}href') or element.get('href')
              for element in svg.findall('.//svg:image', ns)]
report['embedded_images'] = sum(bool(reference and reference.startswith('data:image/'))
                                for reference in references)
report['text_elements'] = len(svg.findall('.//svg:text', ns))

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `atlas-slide-1.svg` in a browser and zoom in. Outlined text and shapes stay sharp. The valley picture retains its original raster resolution. The report checks the image data URLs and counts the SVG text elements.

Outlined text is drawn as paths, so it cannot be selected as text. Enable a text-preserving export policy if search and selection matter, and check font availability in the viewing environment.

See also [Render a slide as SVG](/slides/python-net/render-a-slide-as-an-svg-image/).
