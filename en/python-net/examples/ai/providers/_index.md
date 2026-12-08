---
title: "Configure an AI Provider"
type: docs
weight: 13
url: /python-net/examples/ai/providers/
description: "Send the same short prompt with the dedicated OpenAI client and an OpenAI-compatible client."
---

Send the same short prompt with the dedicated OpenAI client and an OpenAI-compatible client.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Use Python 3.12 and the native prerequisites in [Run the Python Examples](/slides/python-net/examples/getting-started/).

Set `OPENAI_API_KEY` in your environment for an authorized account. The default model is `gpt-4.1-mini`. Set `OPENAI_MODEL` if you use a different available model. `OPENAI_ORG_ID` is optional. For the compatible service, set `SLIDES_AI_BASE_URL` to its OpenAI-compatible API base URL, `SLIDES_AI_MODEL` to its model ID, and `SLIDES_AI_API_KEY` to the token it expects. For a local server that does not require credentials, supply a nonempty placeholder. `SLIDES_AI_TIMEOUT_SECONDS` defaults to 75 seconds. Use only content you are authorized to send. Hosted requests can incur charges. Set `ASPOSE_LICENSE_PATH` for unrestricted presentation output. Evaluation may add watermarks and truncate text read through the SDK. Move any existing nonempty `output/` aside before rerunning.

Keep the `fonts/` folder beside `example.py`. From the extracted folder, run the commands for your operating system.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

## **Complete Program**

```python
import json
import os
from pathlib import Path
import subprocess
import sys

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


def sdk_text(deck):
    return [shape.text_frame.text for slide in deck.slides for shape in slide.shapes
            if isinstance(shape, slides.AutoShape) and shape.text_frame is not None]


def evaluation_limit(deck):
    return any('evaluation version limitation' in text for text in sdk_text(deck))


def report_result(report):
    (output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')


prompt = 'Reply with READY and no other text.'


def call_worker(provider):
    try:
        if provider == 'openai':
            client = openai_client()
        else:
            client = ai.OpenAICompatibleWebClient(required('SLIDES_AI_MODEL'), required('SLIDES_AI_API_KEY'),
                                                  required('SLIDES_AI_BASE_URL'))
        with client:
            reply = client.call_chat_async(prompt).result
    except Exception as error:
        raise SystemExit(f'{provider}: request failed ({type(error).__name__}).') from None
    if not isinstance(reply, str) or reply.strip().rstrip('.').casefold() != 'ready':
        raise SystemExit(f'{provider}: expected the short READY reply.')
    print('READY')


if len(sys.argv) == 3 and sys.argv[1] == '--worker' and sys.argv[2] in {'compatible', 'openai'}:
    call_worker(sys.argv[2])
    sys.exit(0)

for name in ('OPENAI_API_KEY', 'SLIDES_AI_MODEL', 'SLIDES_AI_API_KEY', 'SLIDES_AI_BASE_URL'):
    required(name)
try:
    seconds = int(os.environ.get('SLIDES_AI_TIMEOUT_SECONDS', '75'))
    if seconds <= 0:
        raise ValueError
except ValueError:
    raise SystemExit('SLIDES_AI_TIMEOUT_SECONDS must be a positive integer.') from None

report = {}
for provider in ('compatible', 'openai'):
    # Isolate each native request so the caller can stop waiting at the deadline.
    try:
        child = subprocess.run([sys.executable, str(Path(__file__).resolve()), '--worker', provider],
                               capture_output=True, text=True, timeout=seconds)
    except subprocess.TimeoutExpired:
        raise SystemExit(f'{provider}: request timed out after {seconds} seconds.') from None
    if child.returncode != 0 or child.stdout.strip() != 'READY':
        raise SystemExit(f'{provider}: provider call failed. Check your model, endpoint and credentials.')
    report[f'{provider}_ready'] = True

# Local-only control. This deck is not sent in either request.
output.mkdir(exist_ok=True)
control = output / 'mode-check.pptx'
with slides.Presentation() as mode_check:
    mode_check.slides[0].shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 520, 60).add_text_frame(
        'Local presentation control for the AI provider example')
    mode_check.save(str(control), slides.export.SaveFormat.PPTX)
with slides.Presentation(str(control)) as reopened:
    report['evaluation_truncated'] = evaluation_limit(reopened)
report_result(report)
```

## **Check the Output**

The report records success after both clients receive the expected `READY` reply. `mode-check.pptx` is generated locally solely to show the observed license mode. A missing setting, timeout, or failed request stops the run.

Use credentials intended for each endpoint. Use HTTPS for remote services and plain HTTP only for a server you control locally. The timeout bounds each worker process, including startup. The probe sends a neutral line of text and a hosted provider may charge for the request.

See also [Use an AI provider](/slides/python-net/ai/generator/), [Configure a compatible cloud endpoint](/slides/python-net/ai/translator/).
