---
title: "Sign and Verify Presentations"
type: docs
weight: 12
url: /python-net/examples/protection-signatures/digital-signatures/
description: "Sign a presentation with a disposable self-signed test certificate, then compare a signed copy, a modified copy retaining its signature, and a copy saved after an edit."
---

Sign a presentation with a disposable self-signed test certificate, then compare a signed copy, a modified copy retaining its signature, and a copy saved after an edit.

## **Download and Run**

[Download the complete example](example.zip) and extract it into a writable folder. Keep `fixtures/field-report.pptx` and `fonts/` beside `example.py`. Open a terminal in the extracted directory and use Python 3.12. Follow the native prerequisites in the setup guide. [Run the Python Examples](/slides/python-net/examples/getting-started/)

Install the OpenSSL command-line tool first. On Debian 12, install the `openssl` package if needed. On Windows, use an installed OpenSSL distribution. Run `openssl version` to check PATH, or set `SLIDES_EXAMPLE_OPENSSL` to the full path to the executable if it is outside PATH. The program creates and removes the private key and password-protected certificate bundle in a temporary directory.

- **Windows** — Run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe example.py`.
- **Linux** — Run `python3 -m venv .venv`, then `./.venv/bin/python -m pip install -r requirements.txt` and `./.venv/bin/python example.py`.

Set `ASPOSE_LICENSE_PATH` to your own valid license before running for unrestricted output. Evaluation may truncate text and watermark outputs. Move any existing nonempty `output/` aside before running.

## **Complete Program**

```python
import hashlib
import json
import os
from pathlib import Path
from base64 import b64decode
from secrets import token_urlsafe
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from zipfile import ZipFile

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


openssl = which(os.environ.get('SLIDES_EXAMPLE_OPENSSL') or 'openssl')
if not openssl:
    raise FileNotFoundError('Install OpenSSL and add it to PATH, or set SLIDES_EXAMPLE_OPENSSL.')


def openssl_run(*arguments, input_data=None, env=None):
    return run([openssl, *arguments], input=input_data, env=env,
               check=True, capture_output=True, timeout=30).stdout


signed = output / 'signed.pptx'
tampered = output / 'tampered.pptx'
edited = output / 'edited.pptx'
signer_name = 'Slides example signing certificate'

with TemporaryDirectory(prefix='slides-test-certificate-') as temp:
    private_key = str(Path(temp) / 'private.pem')
    public_cert = str(Path(temp) / 'public.pem')
    pfx = str(Path(temp) / 'certificate.pfx')
    password = token_urlsafe(24)
    key_env = os.environ | {'SLIDES_EXAMPLE_PFX_PASSWORD': password}
    openssl_run('req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '2',
                '-subj', f'/CN={signer_name}', '-keyout', private_key, '-out', public_cert)
    openssl_run('pkcs12', '-export', '-inkey', private_key, '-in', public_cert, '-out', pfx,
                '-passout', 'env:SLIDES_EXAMPLE_PFX_PASSWORD', env=key_env)
    certificate_bytes = openssl_run('x509', '-in', public_cert, '-outform', 'DER')
    with slides.Presentation(str(source)) as presentation:
        report = read_mode(presentation)
        signature = slides.DigitalSignature(pfx, password)
        signature.comments = 'Disposable test signature'
        presentation.digital_signatures.add(signature)
        presentation.save(str(signed), slides.export.SaveFormat.PPTX)

with slides.Presentation(str(signed)) as reopened:
    signatures = list(reopened.digital_signatures)
    report['signed_count'] = len(signatures)
    report['signed_valid'] = len(signatures) == 1 and signatures[0].is_valid

# Read the public certificate embedded in the signed package.
with ZipFile(signed) as package:
    signature_xml = ElementTree.fromstring(package.read('_xmlsignatures/sig1.xml'))
    embedded = signature_xml.find('.//{http://www.w3.org/2000/09/xmldsig#}X509Certificate')
    if embedded is None or not embedded.text:
        raise RuntimeError('The signed package does not contain a signer certificate.')
    public_der = b64decode(embedded.text)
    report['expected_certificate'] = public_der == certificate_bytes
    subject = openssl_run('x509', '-inform', 'DER', '-noout', '-subject', '-nameopt', 'RFC2253', input_data=public_der)
    report['signer'] = subject.decode().strip().removeprefix('subject=').strip()
    report['openssl_version'] = openssl_run('version').decode().strip()

# Change only one signed slide part, retaining the package's signature files.
with ZipFile(signed) as signed_package, ZipFile(tampered, 'w') as changed:
    for part in signed_package.infolist():
        data = signed_package.read(part)
        if part.filename == 'ppt/slides/slide1.xml':
            slide = ElementTree.fromstring(data)
            paragraph = slide.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}t')
            paragraph.text = 'Changed after signing'
            data = ElementTree.tostring(slide, encoding='utf-8')
        changed.writestr(part, data)

with slides.Presentation(str(tampered)) as reopened:
    signatures = list(reopened.digital_signatures)
    report['tampered_count'] = len(signatures)
    report['tampered_valid'] = len(signatures) == 1 and signatures[0].is_valid

# Edit a different copy through the SDK. Inspect how that saved copy is classified.
with slides.Presentation(str(signed)) as reopened:
    reopened.slides[0].shapes[0].text_frame.text = 'Revised field report'
    reopened.save(str(edited), slides.export.SaveFormat.PPTX)
with slides.Presentation(str(edited)) as reopened:
    report['edited_signature_count'] = len(reopened.digital_signatures)

report['source_unchanged'] = hashlib.sha256(source.read_bytes()).hexdigest() == original
(output / 'result.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
```

## **Check the Output**

`signed.pptx` has one valid signature and the report identifies the expected signer. `tampered.pptx` still has a signature, which fails integrity verification after a change to a signed slide. The SDK saves `edited.pptx` without the original signature.

A valid integrity check does not establish a trusted identity. This certificate is self-signed and valid for two days. For real use, verify trust, certificate expiry, revocation, and signing policy separately.

See also [Digital signatures](/slides/python-net/digital-signature-in-powerpoint/).
