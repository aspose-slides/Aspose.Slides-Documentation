---
title: "Generate with a Template or Existing Style"
type: docs
weight: 12
url: /python-net/examples/ai/templates-style/
description: "Generate from a reusable POTX template and from an existing PPTX design. Compare each output with the source theme."
---

Generate from a reusable POTX template and from an existing PPTX design. Compare each output with the source theme.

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
from shutil import copyfile
from tempfile import TemporaryDirectory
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


TEXT_TAG = '{http://schemas.openxmlformats.org/drawingml/2006/main}t'


def saved_text(path):
    with ZipFile(path) as pptx:
        parts = [name for name in pptx.namelist()
                 if name.startswith('ppt/slides/slide') and name.endswith('.xml')]
        return ' '.join(node.text or '' for part in parts
                        for node in ElementTree.fromstring(pptx.read(part)).iter(TEXT_TAG)).casefold()


prompt = ('Create a short English classroom presentation about the water cycle. Cover evaporation, '
          'condensation and precipitation. Write ordinary text slides with a title and short paragraph. '
          'Use no charts, tables or images. For every section in the JSON, use the integer 0 for its type. '
          'Return raw JSON without Markdown code fences or commentary.')


def colors(deck):
    accent = deck.master_theme.color_scheme.accent1.color
    background = deck.masters[0].background.fill_format.solid_fill_color.color
    return {'accent': [accent.r, accent.g, accent.b],
            'master_background': [background.r, background.g, background.b]}


designs = {'water-template.potx': 'from-template', 'existing-style.pptx': 'from-existing-style'}
report = {'designs': {}, 'evaluation_truncated': False}
client = openai_client()
with client, TemporaryDirectory(prefix='slides-ai-') as scratch:
    stage = Path(scratch)
    agent = ai.SlidesAIAgent(client)
    for name, stem in designs.items():
        source = base / 'fixtures' / name
        before = hashlib.sha256(source.read_bytes()).hexdigest()
        target = stage / f'{stem}.pptx'
        with slides.Presentation(str(source)) as design:
            expected = colors(design)
            try:
                with agent.generate_presentation(prompt, ai.PresentationContentAmountType.BRIEF, design) as generated:
                    generated.save(str(target), slides.export.SaveFormat.PPTX)
            except Exception as error:
                raise SystemExit(f'AI generation failed ({type(error).__name__}). Check the service settings.') from None

        with slides.Presentation(str(target)) as reopened:
            save_preview(reopened, stage / f'{stem}.png')
            actual = colors(reopened)
            report['designs'][stem] = {'colors': actual, 'design_retained': actual == expected,
                                       'editable_text': any(text.strip() for text in sdk_text(reopened)),
                                       'topic': 'water' in saved_text(target),
                                       'source_unchanged': hashlib.sha256(source.read_bytes()).hexdigest() == before}
            report['evaluation_truncated'] |= evaluation_limit(reopened)
    output.mkdir(exist_ok=True)
    for file in stage.iterdir():
        copyfile(file, output / file.name)
report_result(report)
```

## **Check the Output**

Open `from-template.pptx` and `from-existing-style.pptx`. The PNG previews show the two master backgrounds. The report compares each source accent and background color with its generated deck and verifies that the source files stayed unchanged.

The source provides the layout and design. The model supplies new content. Review the resulting slide compositions. This example makes one request per design.

See also [Generate presentations with a template](/slides/python-net/ai/generator/), [Customize slide masters](/slides/python-net/customize-slide-masters/).
