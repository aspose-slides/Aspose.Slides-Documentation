---
title: Getting Started
type: docs
weight: 10
url: /python-java/examples/getting-started/
description: "Install the tested Python via Java runtime and build a sample presentation, PDF, and slide image."
---

[Download the starter project](starter.zip) and extract it into a writable folder.

## Set up Python and Java

The examples were exercised on Windows x64 with CPython 3.12.2 and on Ubuntu 24.04 x64 with CPython 3.12.3. Both used Temurin JDK 21.0.10+7 (64-bit), JPype 1.7.1, packaging 26.4, and Aspose.Slides for Python via Java 26.6.0.

Set `JAVA_HOME` to the 64-bit JDK directory before starting Python. On headless Ubuntu, install `fontconfig`, `libfreetype6`, and `fonts-dejavu-core`. Rendering uses the fonts visible to Java. Install or supply the fonts your input actually uses.

From the extracted folder, create a fresh virtual environment and install the pinned wheels.

- Windows PowerShell. Run `py -3.12 -m venv .venv`, then `./.venv/Scripts/python.exe -m pip install --only-binary=:all: --require-hashes -r requirements.txt`.
- Linux. Run `python3.12 -m venv .venv`, then `.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements.txt`.

Install from the [official PyPI release](https://pypi.org/project/aspose-slides-java/26.6.0/). The requirements file pins the distribution and the platform-specific wheels by SHA-256. The wheel supplies `aspose-slides-26.6.0-python.jar` (SHA-256 `513c2ea9a72344a4ea4f5c3df86c2ce1dd1b5d91ca22082ef9c6ebcdb22d5a18`). Import `asposeslides` before starting the JVM to register the bundled JAR on JPype's classpath, then import `asposeslides.api`. Use a fresh Python process if a JVM was already started without that classpath or if the JVM was shut down.

```text
aspose-slides-java==26.6.0 --hash=sha256:f5d8063d39fdd24f1eacb05105c8996b5237e69bf9e590b1619c23a70a6e417b
JPype1==1.7.1 \
    --hash=sha256:d7dad528c73d02987358485dc37fab36edb9ad8bce53533e65f54cff1b68a4bc \
    --hash=sha256:4de86ec7f9f381c7aea8cbbecaa189c020e5fb700620bd96f4762f954757656b
packaging==26.4 --hash=sha256:81383611a09c1bc0b08b76e0fd5829d7c6824c65b27a6aee339da133f4233ea2
```

## Run the starter

For a licensed run, set `ASPOSE_LICENSE_PATH` to the full path to your Aspose.Slides for Python via Java license before running the example. Leave it unset to evaluate. Evaluation adds a watermark to saved outputs and may truncate text returned by API getters. The SDK's saved output and its API-returned text can therefore differ.

On Windows run `./.venv/Scripts/python.exe main.py`. On Linux run `.venv/bin/python main.py`. The program creates one slide, saves it as PPTX and PDF, exports a PNG, and reopens the PPTX. The three files are written under `output/`.

```python
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import ImageFormat, License, Presentation, SaveFormat, ShapeType

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

deck_path = output / "hello.pptx"
presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 80)
    shape.getTextFrame().setText("Hello from Python via Java")
    presentation.save(str(deck_path), SaveFormat.Pptx)
    presentation.save(str(output / "hello.pdf"), SaveFormat.Pdf)

    image = slide.getImage(jpype.JFloat(1.0), jpype.JFloat(1.0))
    try:
        image.save(str(output / "hello.png"), ImageFormat.Png)
    finally:
        image.dispose()
finally:
    presentation.dispose()

reopened = Presentation(str(deck_path))
try:
    print(f"Reopened {reopened.getSlides().size()} slide.")
finally:
    reopened.dispose()
```

## Troubleshoot setup

- If JPype cannot find the JVM, check that `JAVA_HOME` points to the JDK itself and Python and Java are both 64-bit.
- If `asposeslides.api` cannot load a class, start a new Python process, import `asposeslides`, then start the JVM. The package already supplies the JAR.
- If pip finds no matching wheel, check that the interpreter is CPython 3.12 x64 and use the package versions in the download.
- If rendering fails or substitutes typefaces on Linux, check fontconfig and the installed fonts.
- If the SDK rejects a license, check that it is valid for Aspose.Slides for Python via Java.

The starter and [Elements examples](/slides/python-java/examples/elements/) run without calling a provider. AI routines require separate provider credentials and qualification.
