---
title: "Prepare a Distribution Copy"
type: docs
weight: 13
url: /python-net/examples/complete-workflows/distribution-copy/
description: "Make separate PowerPoint and PDF copies for distribution. Remove notes, comments, VBA, and named document properties, then add a visible distribution label."
---

Make separate PowerPoint and PDF copies for distribution. Remove notes, comments, VBA, and named document properties, then add a visible distribution label.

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


def watermark(slide):
    mark = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 38, 340, 640, 52)
    mark.name = 'Distribution label'
    mark.fill_format.fill_type = slides.FillType.NO_FILL
    mark.line_format.fill_format.fill_type = slides.FillType.NO_FILL
    text = mark.add_text_frame('Distribution copy').paragraphs[0].portions[0].portion_format
    text.font_height = 18
    text.latin_font = slides.FontData('Noto Sans')
    text.fill_format.fill_type = slides.FillType.SOLID
    text.fill_format.solid_fill_color.color = slides.Color.from_argb(116, 63, 36)


parser = ArgumentParser()
parser.add_argument('--encrypt-pdf', action='store_true')
parser.add_argument('--output', type=Path, default=Path('output'))
args = parser.parse_args()
configure(args.output)
password = os.environ.get('SLIDES_DISTRIBUTION_PDF_PASSWORD') if args.encrypt_pdf else None
if args.encrypt_pdf and not password:
    raise SystemExit('Set SLIDES_DISTRIBUTION_PDF_PASSWORD for the encrypted PDF option.')
if password and (not password.isascii() or len(password) > 32):
    raise SystemExit('Use a PDF password of 1 to 32 ASCII characters.')

source = base / 'fixtures' / 'review-copy.pptm'
original = file_hash(source)
with slides.Presentation(str(source)) as deck:
    for slide in deck.slides:
        slide.notes_slide_manager.remove_notes_slide()
        watermark(slide)
    for author in deck.comment_authors:
        author.comments.clear()
    deck.comment_authors.clear()
    deck.vba_project = None
    properties = deck.document_properties
    properties.author = ''
    properties.company = ''
    properties.subject = ''
    properties.remove_custom_property('Review status')
    args.output.mkdir(parents=True)
    pptx, pdf = args.output / 'distribution.pptx', args.output / 'distribution.pdf'
    deck.save(str(pptx), slides.export.SaveFormat.PPTX)
    options = slides.export.PdfOptions()
    if password:
        options.password = password
    deck.save(str(pdf), slides.export.SaveFormat.PDF, options)

with ZipFile(pptx) as package:
    members = [name.casefold() for name in package.namelist()]
    macros = any('vbaproject' in name for name in members)
    comments = any(name.startswith('ppt/comments/') for name in members)
    notes = any(name.startswith('ppt/notesslides/notesslide') for name in members)
with slides.Presentation(str(pptx)) as reopened:
    props = reopened.document_properties
    title = named(reopened.slides[0], 'Heading').text_frame.text
    report = {'notes_removed': not notes, 'comments_removed': not comments and len(reopened.comment_authors) == 0,
              'vba_removed': not macros and reopened.vba_project is None,
              'selected_properties_cleared': not (props.author or props.company or props.subject),
              'custom_property_removed': not props.contains_custom_property('Review status'),
              'watermarks': sum(any(shape.name == 'Distribution label' for shape in slide.shapes) for slide in reopened.slides),
              'source_unchanged': file_hash(source) == original,
              'evaluation_truncated': 'evaluation version limitation' in title}
reader = PdfReader(pdf, password=password, strict=True)
report.update(pdf_encrypted=reader.is_encrypted, pdf_pages=len(reader.pages))
write_report(args.output, report)
```

## **Check the Output**

The supplied two-slide input stays unchanged. The report verifies that the output has no slide notes, slide comments or VBA project, and that the author, company, subject, and Review status fields were cleared. Both slides carry the distribution label.

For the optional password-protected PDF, set `SLIDES_DISTRIBUTION_PDF_PASSWORD` and run the same interpreter with `example.py --encrypt-pdf --output protected-output`. Use 1 to 32 ASCII characters because this export mode ignores bytes beyond the first 32. Review slides, hidden content, other metadata, attachments, and embedded files before sharing sensitive presentations.

See also [Speaker notes](/slides/python-net/presentation-notes/), [Presentation properties](/slides/python-net/presentation-properties/), [PDF security](/slides/python-net/convert-powerpoint-to-pdf/).
