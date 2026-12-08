---
title: "Build a Presentation Preview Gallery"
type: docs
weight: 12
url: /python-net/examples/complete-workflows/thumbnail-gallery/
description: "Render an ordered thumbnail gallery from a folder of presentations. Save a static HTML view and a reusable JSON index."
---

Render an ordered thumbnail gallery from a folder of presentations. Save a static HTML view and a reusable JSON index.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/` and `fonts/` beside `example.py`. Use Python 3.12 with the setup guide’s native dependencies. Run the commands for your operating system from the extracted folder. [Run the Python Examples](/slides/python-net/examples/getting-started/).

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

Set `ASPOSE_LICENSE_PATH` to your own valid license before running for unrestricted output. Evaluation may truncate text and add watermarks. Choose a new `--output` folder for each run.

## **Complete Program**

```python
from argparse import ArgumentParser
import hashlib
import json
import os
from pathlib import Path
from html import escape

import aspose.slides as slides

base = Path(__file__).resolve().parent


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def configure(output):
    if output.exists():
        raise SystemExit('Choose a new output folder. Existing files are preserved.')
    fonts = base / 'fonts'
    if not (fonts / 'NotoSans-Regular.ttf').is_file():
        raise SystemExit('Extract the fonts folder beside example.py.')
    if license_path := os.environ.get('ASPOSE_LICENSE_PATH'):
        slides.License().set_license(license_path)
    slides.FontsLoader.load_external_fonts([str(fonts)])


def write_report(output, report):
    (output / 'result.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')


parser = ArgumentParser()
parser.add_argument('--inputs', type=Path, default=base / 'fixtures')
parser.add_argument('--output', type=Path, default=Path('output'))
args = parser.parse_args()
configure(args.output)
sources = sorted(args.inputs.glob('*.pptx'), key=lambda path: (path.name.casefold(), path.name))
if not sources:
    raise SystemExit('The input folder has no PPTX files.')
original = {path: file_hash(path) for path in sources}
args.output.mkdir(parents=True)
images = args.output / 'images'
images.mkdir()
entries = []

for deck_index, source in enumerate(sources, start=1):
    with slides.Presentation(str(source)) as deck:
        for number, slide in enumerate(deck.slides, start=1):
            if slide.hidden:
                continue
            matching = [shape for shape in slide.shapes if shape.name == 'Title' and isinstance(shape, slides.AutoShape)]
            title = matching[0].text_frame.text if matching else f'Slide {number}'
            relative = f'images/deck-{deck_index:03d}-slide-{number:03d}.png'
            with slide.get_image(slides.Size(320, 180)) as thumbnail:
                thumbnail.save(str(args.output / relative), slides.ImageFormat.PNG)
            entries.append({'source': source.name, 'slide': number, 'title': title, 'thumbnail': relative})

(args.output / 'gallery.json').write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding='utf-8')
cards = []
for entry in entries:
    label = f'{entry["source"]} · Slide {entry["slide"]} · {entry["title"]}'
    cards.append(f'<figure><img src="{escape(entry["thumbnail"])}" alt="{escape(label)}" '
                 f'width="320" height="180"><figcaption>{escape(label)}</figcaption></figure>')
html = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Presentation preview gallery</title>
<style>
body{font:16px system-ui;margin:2rem;color:#162f4b;background:#f3f6f8}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,18rem),1fr));gap:1rem}
figure{min-width:0;margin:0;background:white;padding:1rem;border-radius:0.5rem}
img{display:block;max-width:100%;height:auto}
figcaption{margin-top:0.5rem;overflow-wrap:anywhere}
</style><h1>Presentation preview gallery</h1><main>
"""
(args.output / 'index.html').write_text(html + '\n'.join(cards) + '</main></html>\n', encoding='utf-8')
write_report(args.output, {'source_order': [path.name for path in sources],
                           'slide_order': [entry['slide'] for entry in entries],
                           'image_count': len(entries),
                           'evaluation_truncated': any('evaluation version limitation' in entry['title'] for entry in entries),
                           'inputs_unchanged': all(file_hash(path) == old for path, old in original.items())})
```

## **Check the Output**

Open `output/index.html` in a browser. The four thumbnails appear in filename order and in source slide order within each deck. Both quarterly overview slides are listed, with their source filenames and original slide numbers.

The sample uses numbered image paths and escapes the title and filename labels. It skips hidden slides and preserves the original slide numbers. Set `--inputs` for a different folder of widescreen PPTX decks and keep the `images/` folder beside the index.

See also [Render slides as images](/slides/python-net/convert-slide/), [Export PNGs](/slides/python-net/convert-powerpoint-to-png/).
