---
title: "Assemble a Customer Proposal"
type: docs
weight: 11
url: /python-net/examples/complete-workflows/customer-proposal/
description: "Build a proposal from a customer request and a product deck. Fill the customer fields and keep the selected slides in the requested order with their source design."
---

Build a proposal from a customer request and a product deck. Fill the customer fields and keep the selected slides in the requested order with their source design.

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
from zipfile import ZipFile

import aspose.slides as slides
from pypdf import PdfReader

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


def named(slide, name):
    matches = [shape for shape in slide.shapes if shape.name == name]
    if len(matches) != 1:
        raise SystemExit(f'Expected one shape named {name}.')
    return matches[0]


def text_field(data, name):
    value = data.get(name)
    if not isinstance(value, str) or not value.strip():
        raise SystemExit(f'Request must provide a nonempty {name}.')
    return value.strip()


def background_rgb(slide):
    color = slide.layout_slide.master_slide.background.fill_format.solid_fill_color.color
    return [color.r, color.g, color.b]


parser = ArgumentParser()
parser.add_argument('--request', type=Path, default=base / 'fixtures' / 'request.json')
parser.add_argument('--output', type=Path, default=Path('output'))
args = parser.parse_args()
configure(args.output)
request = json.loads(args.request.read_text(encoding='utf-8-sig'))
if not isinstance(request, dict):
    raise SystemExit('Request must be a JSON object.')
customer, contact = text_field(request, 'customer'), text_field(request, 'contact')
product_ids = request.get('products')
if not isinstance(product_ids, list) or not product_ids or not all(isinstance(item, str) and item for item in product_ids):
    raise SystemExit('Request must contain a nonempty list of product IDs.')
if len(product_ids) != len(set(product_ids)):
    raise SystemExit('Each requested product ID must occur once.')

cover = base / 'fixtures' / 'proposal-cover.pptx'
catalog = base / 'fixtures' / 'product-catalog.pptx'
original = {path: file_hash(path) for path in (cover, catalog, args.request)}
with slides.Presentation(str(cover)) as proposal, slides.Presentation(str(catalog)) as products:
    found = {slide.name: slide for slide in products.slides if not slide.hidden}
    if missing := [key for key in product_ids if key not in found]:
        raise SystemExit('Unknown or unavailable product IDs: ' + ', '.join(missing))
    cover_slide = proposal.slides[0]
    named(cover_slide, 'Customer').text_frame.text = customer
    named(cover_slide, 'Contact').text_frame.text = contact
    for key in product_ids:
        added = proposal.slides.add_clone(found[key])
        added.name = key
    args.output.mkdir(parents=True)
    pptx, pdf = args.output / 'proposal.pptx', args.output / 'proposal.pdf'
    proposal.save(str(pptx), slides.export.SaveFormat.PPTX)
    proposal.save(str(pdf), slides.export.SaveFormat.PDF)

pages = PdfReader(pdf, strict=True).pages
cover_text = pages[0].extract_text()
with slides.Presentation(str(pptx)) as reopened, ZipFile(pptx) as package:
    title = named(reopened.slides[0], 'Heading').text_frame.text
    leftovers = any(b'{{' in package.read(name) for name in package.namelist()
                    if name.startswith('ppt/slides/slide') and name.endswith('.xml'))
    report = {'product_order': [slide.name for slide in list(reopened.slides)[1:]],
              'backgrounds': [background_rgb(slide) for slide in reopened.slides],
              'customer_in_pdf': customer in cover_text and contact in cover_text,
              'leftover_markers': leftovers, 'slides': len(reopened.slides), 'pdf_pages': len(pages),
              'inputs_unchanged': all(file_hash(path) == before for path, before in original.items()),
              'evaluation_truncated': 'evaluation version limitation' in title}
write_report(args.output, report)
```

## **Check the Output**

The cover shows Café Nord and Morgan Rivera. The next two slides are Light sensor and Field station. Open `proposal.pptx` to see the cover and product styles, and open `proposal.pdf` to inspect the three pages.

Set `--request` to use another customer request with the same fields. The example rejects unknown, hidden or repeated product IDs before writing files. Use a new `--output` directory for each customer.

See also [Merge presentations](/slides/python-net/merge-presentation/), [Clone slides](/slides/python-net/clone-slides/).
