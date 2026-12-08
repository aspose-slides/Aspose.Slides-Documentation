---
title: "Set Editing Protection"
type: docs
weight: 11
url: /python-net/examples/protection-signatures/write-protection/
description: "Set an editing password and ask the viewer to open a PPTX copy in read-only mode. Validate the editing password before clearing the restriction on another copy."
---

Set an editing password and ask the viewer to open a PPTX copy in read-only mode. Validate the editing password before clearing the restriction on another copy.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/field-report.pptx` and `fonts/` beside `example.py`. Open a terminal in the extracted directory and use Python 3.12. Follow the native prerequisites in the setup guide. [Run the Python Examples](/slides/python-net/examples/getting-started/)

Set `SLIDES_EXAMPLE_EDIT_PASSWORD` to choose the test editing password. The example generates one in memory if the variable is unset.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

Set `ASPOSE_LICENSE_PATH` to your own valid license before running for unrestricted output. Evaluation may truncate text and watermark outputs. Move any existing nonempty `output/` aside before running.

## **Complete Program**

```python
import hashlib
import json
import os
from pathlib import Path
from secrets import token_urlsafe

import aspose.slides as slides

base = Path(__file__).resolve().parent
source = base / 'fixtures' / 'field-report.pptx'
output = Path.cwd() / 'output'
if output.exists() and (not output.is_dir() or any(output.iterdir())):
    raise FileExistsError('Move the existing output aside or run in a clean folder.')
fonts = base / 'fonts'
if not (fonts / 'NotoSans-Regular.ttf').is_file():
    raise FileNotFoundError('Extract the supplied fonts folder beside example.py.')

license_path = os.environ.get('ASPOSE_LICENSE_PATH')
if license_path:
    slides.License().set_license(license_path)
slides.FontsLoader.load_external_fonts([str(fonts)])
original = hashlib.sha256(source.read_bytes()).hexdigest()
output.mkdir(exist_ok=True)


def read_mode(presentation):
    title = presentation.slides[0].shapes[0].text_frame.text
    return {'source_title': title, 'evaluation_truncated': 'evaluation version limitation' in title}


password = os.environ.get('SLIDES_EXAMPLE_EDIT_PASSWORD') or token_urlsafe(20)
protected = output / 'editing-protected.pptx'
unrestricted = output / 'editing-restriction-removed.pptx'

with slides.Presentation(str(source)) as presentation:
    report = read_mode(presentation)
    protection = presentation.protection_manager
    protection.set_write_protection(password)
    protection.read_only_recommended = True
    presentation.save(str(protected), slides.export.SaveFormat.PPTX)

# The edit password is checked separately from opening the file.
with slides.Presentation(str(protected)) as reopened:
    protection = reopened.protection_manager
    report.update(opens_without_password=len(reopened.slides) == 1, encrypted=protection.is_encrypted,
                  write_protected=protection.is_write_protected, read_only_recommended=protection.read_only_recommended,
                  correct_edit_password=protection.check_write_protection(password),
                  wrong_edit_password=protection.check_write_protection(password + '-wrong'))
    if not report['correct_edit_password']:
        raise RuntimeError('The supplied editing password did not match.')
    protection.remove_write_protection()
    protection.read_only_recommended = False
    reopened.save(str(unrestricted), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(unrestricted)) as reopened:
    protection = reopened.protection_manager
    report['restriction_removed'] = not protection.is_write_protected and not protection.read_only_recommended

report['source_unchanged'] = hashlib.sha256(source.read_bytes()).hexdigest() == original
(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

`editing-protected.pptx` opens without an opening password. The JSON report shows the saved write protection and read-only recommendation, and records that the correct editing password matches. `editing-restriction-removed.pptx` has both settings cleared.

An editing password controls modification in supporting applications. It does not encrypt the file or restrict who can read it. A read-only recommendation is advisory, and shape locks apply to individual slide objects.

See also [Write-protect a presentation](/slides/python-net/write-protected-presentation/), [Read-only presentations](/slides/python-net/read-only-presentation/).
