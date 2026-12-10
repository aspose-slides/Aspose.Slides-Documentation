---
title: Section
type: docs
weight: 90
url: /python-java/examples/elements/section/
keywords:
- code example
- section
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Manage presentation sections in Aspose.Slides for Python via Java: add, access, remove, and rename sections with Python code examples."
---

Examples for managing presentation sections—add, access, remove, and rename them programmatically using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Section**

Create a section that starts at a specific slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    # Specify the slide that marks the beginning of the section.
    presentation.getSections().addSection("New Section", slide)

    observed = str(presentation.getSections().get_Item(0).getName())
    presentation.save(str(output / "add_a_section.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_section.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access a Section**

Read section information from a presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    presentation.getSections().addSection("My Section", slide)

    # Access a section by index.
    section = presentation.getSections().get_Item(0)
    section_name = section.getName()
    print(section_name)

    observed = str(section_name)
    presentation.save(str(output / "access_a_section.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_section.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Section**

Delete a previously added section.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    section = presentation.getSections().addSection("Temporary Section", slide)

    # Remove the first section.
    presentation.getSections().removeSection(section)

    observed = [presentation.getSections().size(), presentation.getSlides().size()]
    presentation.save(str(output / "remove_a_section.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_section.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Rename a Section**

Change the name of an existing section.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    presentation.getSections().addSection("Old Name", slide)

    section = presentation.getSections().get_Item(0)
    section.setName("New Name")

    observed = str(section.getName())
    presentation.save(str(output / "rename_a_section.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "rename_a_section.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
