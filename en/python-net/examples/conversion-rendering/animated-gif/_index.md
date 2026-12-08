---
title: "Export an Animated GIF"
type: docs
weight: 19
url: /python-net/examples/conversion-rendering/animated-gif/
description: "Create a 320 × 180 animated GIF from the visible slides with settings for hold time and transition frame rate."
---

Create a 320 × 180 animated GIF from the visible slides with settings for hold time and transition frame rate.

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
    options = slides.export.GifOptions()
    options.frame_size = slides.Size(320, 180)
    options.default_delay = 900
    options.transition_fps = 12
    options.export_hidden_slides = False
    presentation.save(str(output / 'atlas.gif'), slides.export.SaveFormat.GIF, options)

with Image.open(output / 'atlas.gif') as image:
    report['size'] = list(image.size)
    report['frames'] = image.n_frames
    report['duration_ms'] = []
    for index in range(image.n_frames):
        image.seek(index)
        report['duration_ms'].append(image.info.get('duration', 0))
report['is_animated'] = report['frames'] > 1
report['has_timing'] = all(duration > 0 for duration in report['duration_ms'])

(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `atlas.gif` in a viewer that plays animation. The visible slides advance and the report lists the decoded frame times. The supplied deck includes its own slide advance timings, which take precedence over the export fallback delay.

GIF is a silent raster preview. Timing and transition details can differ from slide-show playback. Click-triggered interaction cannot be carried into the linear GIF.

See also [Animated GIF export](/slides/python-net/convert-powerpoint-to-animated-gif/), [PowerPoint animation](/slides/python-net/powerpoint-animation/).
