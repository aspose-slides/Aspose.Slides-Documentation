---
title: "Open and Encrypt Presentations"
type: docs
weight: 10
url: /python-net/examples/protection-signatures/passwords/
description: "Encrypt a PPTX copy with an opening password, supply that password to load it, and save a second copy with encryption removed."
---

Encrypt a PPTX copy with an opening password, supply that password to load it, and save a second copy with encryption removed.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/field-report.pptx` and `fonts/` beside `example.py`. Open a terminal in the extracted directory and use Python 3.12. Follow the native prerequisites in the setup guide. [Run the Python Examples](/slides/python-net/examples/getting-started/)

To choose a password that you can use later in a viewer, set `SLIDES_EXAMPLE_OPEN_PASSWORD` before running. The sample otherwise generates one for this run and keeps it in memory.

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


password = os.environ.get('SLIDES_EXAMPLE_OPEN_PASSWORD') or token_urlsafe(20)
encrypted = output / 'encrypted.pptx'
unlocked = output / 'decrypted.pptx'

with slides.Presentation(str(source)) as presentation:
    report = read_mode(presentation)
    presentation.protection_manager.encrypt(password)
    presentation.save(str(encrypted), slides.export.SaveFormat.PPTX)

for key, attempt in [('wrong_password_rejected', password + '-wrong'),
                     ('missing_password_rejected', None)]:
    load = slides.LoadOptions()
    if attempt is not None:
        load.password = attempt
    try:
        with slides.Presentation(str(encrypted), load):
            report[key] = False
    except slides.InvalidPasswordException:
        report[key] = True

load = slides.LoadOptions()
load.password = password
with slides.Presentation(str(encrypted), load) as presentation:
    report['encrypted_copy_opens_with_password'] = presentation.protection_manager.is_encrypted
    presentation.protection_manager.remove_encryption()
    presentation.save(str(unlocked), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(unlocked)) as presentation:
    report['unencrypted_copy_opens_without_password'] = not presentation.protection_manager.is_encrypted

report['source_unchanged'] = hashlib.sha256(source.read_bytes()).hexdigest() == original
(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

Open `encrypted.pptx` with the supplied password. A wrong or missing password fails. `decrypted.pptx` opens without a password. The program checks that the supplied source file is unchanged.

Removing encryption makes the new copy readable without a password. Keep the unencrypted copy in an appropriate location. This opening password is separate from an editing password.

See also [Password protection](/slides/python-net/password-protected-presentation/), [Open presentations](/slides/python-net/open-presentation/).
