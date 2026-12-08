---
title: "Generate a Presentation with AI"
type: docs
weight: 10
url: /python-net/examples/ai/generate/
description: "Turn a short water-cycle prompt into an editable PowerPoint presentation and inspect the first slide."
---

Turn a short water-cycle prompt into an editable PowerPoint presentation and inspect the first slide.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Use Python 3.12 and the native prerequisites in [Run the Python Examples](/slides/python-net/examples/getting-started/).

Set `OPENAI_API_KEY` in your environment for an authorized account. The default model is `gpt-4.1-mini`. Set `OPENAI_MODEL` if you use a different available model. `OPENAI_ORG_ID` is optional. Use only content you are authorized to send. Hosted requests can incur charges. Set `ASPOSE_LICENSE_PATH` for unrestricted presentation output. Evaluation may add watermarks and truncate text read through the SDK. Move any existing nonempty `output/` aside before rerunning.

Keep the `fonts/` folder beside `example.py`. From the extracted folder, run the commands for your operating system.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

## **Complete Program**

```python
import json
import os
from pathlib import Path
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

client = openai_client()
output.mkdir(exist_ok=True)
result_path = output / 'water-cycle.pptx'
with client:
    agent = ai.SlidesAIAgent(client)
    try:
        with agent.generate_presentation(prompt, ai.PresentationContentAmountType.BRIEF) as generated:
            if len(generated.slides) < 2:
                raise ValueError('too few slides')
            generated.save(str(result_path), slides.export.SaveFormat.PPTX)
    except Exception as error:
        raise SystemExit(f'AI generation failed ({type(error).__name__}). Check the service settings.') from None

with slides.Presentation(str(result_path)) as reopened:
    save_preview(reopened, output / 'water-cycle.png')
    terms = saved_text(result_path)
    report_result({'multiple_slides': len(reopened.slides) >= 2,
                   'editable_text': any(text.strip() for text in sdk_text(reopened)),
                   'water_cycle_terms': all(word in terms for word in ('evapor', 'condens', 'precipit')),
                   'evaluation_truncated': evaluation_limit(reopened)})
```

## **Check the Output**

The example saves `water-cycle.pptx` and `water-cycle.png`. Open the presentation to change the generated text. The report checks that the file contains editable text and covers evaporation, condensation, and precipitation.

Model wording and slide order can vary. Review the science and layout before reuse. This example asks for text-only slides.

See also [Generate presentations with AI](/slides/python-net/ai/generator/).
