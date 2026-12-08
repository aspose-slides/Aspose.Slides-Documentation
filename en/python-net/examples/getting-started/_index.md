---
title: "Run the Python Examples"
type: docs
weight: 1
url: /python-net/examples/getting-started/
description: "Install Aspose.Slides for Python via .NET, run complete examples in a virtual environment, and check presentation, PDF and image output."
---

Use this guide to run the Python task examples and their complete downloads. The existing [Elements examples](/slides/python-net/examples/elements/) demonstrate individual slide objects and list their own inputs.

## **Download and Run**

[Download the setup example](example.zip), extract the entire archive into a writable folder, and open a terminal there. Keep the supplied fonts and license notice with the Python file.

The examples use **Aspose.Slides 26.11.0**. This setup was tested with **CPython 3.12.2 on Windows x64** and **CPython 3.12.16 on Debian 12 x64**. These are the qualified combinations for this collection; see [installation](/slides/python-net/installation/) for the library's wider platform requirements.

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python example.py
```

On Debian 12, install the native dependencies first:

```bash
sudo apt-get update
sudo apt-get install -y libgdiplus libicu72 libssl3 libfontconfig1 libfreetype6 libx11-6 libxext6 libxrender1 fonts-dejavu-core
```

Then create an environment and run the example:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py
```

Use each download's requirements file: a web or AI example may have additional dependencies. Creating an environment with an unsupported interpreter or architecture does not make a compatible wheel available.

## **Check the Result**

The program creates an `output` folder containing a one-slide `example.pptx`, a one-page `example.pdf`, a 320 × 180 `example.png`, and `result.json`. Open the presentation and preview image to inspect the result. No input presentation is overwritten.

Without a license, saved text is truncated and the rendered output has an evaluation watermark. The JSON report records the observed truncation. For unrestricted output, set `ASPOSE_LICENSE_PATH` to your own valid license file before running the same program. See [licensing](/slides/python-net/licensing/). The download contains no product license.

## **Copy the Complete Program**

The following is the exact program in the download. It requires the supplied `fonts` folder alongside the Python file and the package installed above. The Noto Sans font is redistributed with its SIL Open Font License and source information.

```python
import json
import os
from pathlib import Path

import aspose.slides as slides

base = Path(__file__).resolve().parent
output = Path.cwd() / 'output'
output.mkdir(exist_ok=True)

license_path = os.environ.get('ASPOSE_LICENSE_PATH')
if license_path:
    slides.License().set_license(license_path)

slides.FontsLoader.load_external_fonts([str(base / 'fonts')])
message = 'Python example verification'
with slides.Presentation() as presentation:
    shape = presentation.slides[0].shapes.add_auto_shape(
        slides.ShapeType.RECTANGLE, 30, 30, 400, 100)
    shape.add_text_frame(message)
    shape.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData('Noto Sans')
    presentation.save(str(output / 'example.pptx'), slides.export.SaveFormat.PPTX)
    presentation.save(str(output / 'example.pdf'), slides.export.SaveFormat.PDF)
    size = presentation.slide_size.size
    with presentation.slides[0].get_image(320 / size.width, 180 / size.height) as image:
        image.save(str(output / 'example.png'), slides.ImageFormat.PNG)

with slides.Presentation(str(output / 'example.pptx')) as reopened:
    text = reopened.slides[0].shapes[0].text_frame.text
    assert len(reopened.slides) == 1

truncated = 'evaluation version limitation' in text
assert text == message if license_path else truncated
result = {'slides': 1, 'licensed': bool(license_path), 'text': text,
          'text_preserved': text == message, 'evaluation_truncated': truncated}
(output / 'result.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result))
```

## **Troubleshooting**

- **No matching distribution:** check the Python version, operating system and architecture against the installation requirements. Install into the same interpreter used to run the example.
- **Missing native library on Linux:** install the distribution-specific dependencies above for the tested Debian 12 environment. Do not replace system libraries based on a guide for another distribution.
- **Missing fonts or different line breaks:** extract the whole download and preserve its font folder. A file that opens successfully can still render differently with substituted fonts.
- **Truncated text or a watermark:** this is evaluation behavior. Verify that your license is valid for the package version and that `ASPOSE_LICENSE_PATH` points to that file.
- **Missing credentials or certificates:** follow the specific example's prerequisite instructions. A configured endpoint, key, certificate or private license is never included in a public download.

The examples run locally. API, worker and container recipes explain their own process and temporary-file handling; they are teaching projects rather than a production hosting service.
