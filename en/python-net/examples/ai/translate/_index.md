---
title: "Translate Presentation Text with AI"
type: docs
weight: 11
url: /python-net/examples/ai/translate/
description: "Translate a synthetic English slide into French, including grouped text and table cells. Keep the original presentation intact."
---

Translate a synthetic English slide into French, including grouped text and table cells. Keep the original presentation intact.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Use Python 3.12 and the native prerequisites in [Run the Python Examples](/slides/python-net/examples/getting-started/).

Set `OPENAI_API_KEY` in your environment for an authorized account. The default model is `gpt-4.1-mini`. Set `OPENAI_MODEL` if you use a different available model. `OPENAI_ORG_ID` is optional. Use only content you are authorized to send. Hosted requests can incur charges. Set `ASPOSE_LICENSE_PATH` for unrestricted presentation output. Evaluation may add watermarks and truncate text read through the SDK. Move any existing nonempty `output/` aside before rerunning.

Keep the `fonts/` folder beside `example.py` along with the supplied `fixtures/` folder. From the extracted folder, run the commands for your operating system.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

## **Complete Program**

```python
import json
import os
from pathlib import Path
import hashlib
import unicodedata
from xml.etree import ElementTree
from zipfile import ZipFile

import aspose.slides as slides
from aspose.slides import ai

base = Path(__file__).resolve().parent
output = Path.cwd() / 'output'
if output.exists() and (not output.is_dir() or any(output.iterdir())):
    raise SystemExit('Move the existing output aside or run in a clean folder.')
fonts = base / 'fonts'
if not (fonts / 'NotoSans-Regular.ttf').is_file():
    raise SystemExit('Extract the supplied fonts folder beside example.py.')
if license_path := os.environ.get('ASPOSE_LICENSE_PATH'):
    slides.License().set_license(license_path)
slides.FontsLoader.load_external_fonts([str(fonts)])


def required(name):
    value = os.environ.get(name, '').strip()
    if not value:
        raise SystemExit(f'Set {name} before running the example.')
    return value


def openai_client():
    model = os.environ.get('OPENAI_MODEL', 'gpt-4.1-mini')
    try:
        return ai.OpenAIWebClient(model, required('OPENAI_API_KEY'), os.environ.get('OPENAI_ORG_ID', ''))
    except Exception:
        raise SystemExit('OpenAI client configuration failed. Check your model and organization settings.') from None


def save_preview(deck, destination):
    with deck.slides[0].get_image(slides.Size(640, 360)) as image:
        image.save(str(destination), slides.ImageFormat.PNG)


def sdk_text(deck):
    return [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
            if isinstance(shape, slides.AutoShape) and shape.text_frame is not None]


def evaluation_limit(deck):
    return any('evaluation version limitation' in text for text in sdk_text(deck))


def report_result(report):
    (output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')


namespaces = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
              'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}


def text_at(root, path):
    text = ' '.join(node.text or '' for node in root.findall(path, namespaces))
    return unicodedata.normalize('NFKD', text).encode('ascii', errors='ignore').decode().casefold()


def geometry(deck):
    # These are the original text box, group and table. Evaluation adds watermark shapes.
    shapes = list(deck.slides[0].shapes)[:3]
    return [tuple(round(value, 2) for value in (shape.x, shape.y, shape.width, shape.height)) for shape in shapes]


source = base / 'fixtures' / 'translation-source.pptx'
original = hashlib.sha256(source.read_bytes()).hexdigest()
target = output / 'translated.pptx'
client = openai_client()
output.mkdir(exist_ok=True)
with client, slides.Presentation(str(source)) as deck:
    before = geometry(deck)
    save_preview(deck, output / 'source.png')
    try:
        ai.SlidesAIAgent(client).translate(deck, 'French')
    except Exception as error:
        raise SystemExit(f'AI translation failed ({type(error).__name__}). Check the service settings.') from None
    deck.save(str(target), slides.export.SaveFormat.PPTX)

with ZipFile(target) as pptx:
    xml = ElementTree.fromstring(pptx.read('ppt/slides/slide1.xml'))
    body = text_at(xml, './/p:spTree/p:sp//a:t')
    group = text_at(xml, './/p:grpSp//a:t')
    cells = [text_at(cell, './/a:t') for cell in xml.findall('.//a:tbl/a:tr/a:tc', namespaces)]

with slides.Presentation(str(target)) as reopened:
    save_preview(reopened, output / 'translated.png')
    limited = evaluation_limit(reopened)
    afterward = geometry(reopened)
    greeting = group.startswith(('bonjour', 'bon matin')) or (limited and group.startswith(('bon ...', 'bon m...')))
    second_cell = cells[1] if len(cells) == 2 else ''
    boat_color = 'bleu' in second_cell and any(noun in second_cell for noun in ('bateau', 'barque', 'canot', 'embarcation'))
    abbreviated_boat = limited and second_cell.startswith(('bleu', 'batea', 'barqu', 'canot', 'embar'))
    report_result({'title_translated': body.startswith(('bonjour', 'salut')),
                   'group_translated': greeting,
                   'table_translated': len(cells) == 2 and cells[0].startswith('merci') and (boat_color or abbreviated_boat),
                   'shape_positions_and_widths_retained': [item[:3] for item in before] == [item[:3] for item in afterward],
                   'shape_bounds_retained': before == afterward,
                   'source_unchanged': hashlib.sha256(source.read_bytes()).hexdigest() == original,
                   'evaluation_truncated': limited})
```

## **Check the Output**

Open `translated.pptx` and compare `source.png` with `translated.png`. Check the title, the grouped greeting, and both table cells. The report checks the expected French words in these separate objects and compares the saved shape bounds.

Retained shapes can still contain text that wraps or overflows. Review language, spelling, fonts, and layout in the target file. In evaluation mode, translated truncation warnings can expand the table row, and the saved file retains the watermark. The workflow sends the slide text to the configured service.

See also [Translate presentations with AI](/slides/python-net/ai/translator/).
