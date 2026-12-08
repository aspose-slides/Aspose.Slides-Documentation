---
title: "Protect Exported PDF Files"
type: docs
weight: 13
url: /python-net/examples/protection-signatures/pdf-security/
description: "Export a password-protected PDF and check the password and embedded permission bits with an independent PDF reader."
---

Export a password-protected PDF and check the password and embedded permission bits with an independent PDF reader.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/field-report.pptx` and `fonts/` beside `example.py`. Open a terminal in the extracted directory and use Python 3.12. Follow the native prerequisites in the setup guide. [Run the Python Examples](/slides/python-net/examples/getting-started/)

Set `SLIDES_EXAMPLE_PDF_PASSWORD` to a password of 1 to 32 ASCII characters. This export mode uses only the first 32 bytes. If the variable is unset, the example generates a password for its own checks without printing it.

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
from pypdf import PasswordType, PdfReader
from pypdf.constants import UserAccessPermissions
from pypdf.errors import FileNotDecryptedError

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


password = os.environ.get('SLIDES_EXAMPLE_PDF_PASSWORD') or token_urlsafe(20)
if not password.isascii() or len(password) > 32:
    raise SystemExit('Use a PDF password of 1 to 32 ASCII characters.')
protected = output / 'protected.pdf'
options = slides.export.PdfOptions()
options.password = password
options.access_permissions = slides.export.PdfAccessPermissions.PRINT_DOCUMENT

with slides.Presentation(str(source)) as presentation:
    report = read_mode(presentation)
    presentation.save(str(protected), slides.export.SaveFormat.PDF, options)

locked = PdfReader(protected, strict=True)
report['encrypted'] = locked.is_encrypted
try:
    len(locked.pages)
    report['missing_password_rejected'] = False
except FileNotDecryptedError:
    report['missing_password_rejected'] = True
wrong = PdfReader(protected, strict=True)
wrong_password = ('!' if password[0] != '!' else '?') + password[1:]
report['wrong_password_rejected'] = wrong.decrypt(wrong_password) == PasswordType.NOT_DECRYPTED

reader = PdfReader(protected, strict=True)
report['accepted_user_password'] = reader.decrypt(password) == PasswordType.USER_PASSWORD
report['page_count'] = len(reader.pages)
permissions = reader.user_access_permissions
report['printing_requested'] = bool(permissions & UserAccessPermissions.PRINT)
report['copying_requested'] = bool(permissions & UserAccessPermissions.EXTRACT)
report['modification_requested'] = bool(permissions & UserAccessPermissions.MODIFY)

report['source_unchanged'] = hashlib.sha256(source.read_bytes()).hexdigest() == original
(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

`protected.pdf` contains one page. The report shows that a correct opening password is accepted and that a wrong or missing password is rejected. Printing is requested and the copy and modification permissions are clear.

PDF permissions depend on the viewer and do not guarantee that a reader cannot copy content. These Slides options expose an opening password and permission flags. They do not let you assign a separate owner password.

See also [PDF export and security](/slides/python-net/convert-powerpoint-to-pdf/).
