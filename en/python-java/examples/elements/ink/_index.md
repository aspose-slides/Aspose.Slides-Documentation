---
title: Ink
type: docs
weight: 180
url: /python-java/examples/elements/ink/
keywords:
- code example
- ink
- access ink
- remove ink
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Access and remove ink shapes in Aspose.Slides for Python via Java presentations, including PPT, PPTX, and ODP files."
---

This article provides examples of accessing existing ink shapes and removing them using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

{{% alert color="info" title="Note" %}}
Ink shapes represent user input from specialized devices. Aspose.Slides cannot create new ink strokes programmatically, but you can read and modify existing ink.
{{% /alert %}}

## **Access Ink**

Read the tags from the first ink shape on a slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import Ink, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation(str(ROOT / "fixtures/ink-tagged.pptx"))
try:
    slide = presentation.getSlides().get_Item(0)
    shape = next(shape for shape in slide.getShapes() if isinstance(shape, Ink))
    tags = shape.getCustomData().getTags()
    tag_name = str(tags.getNameByIndex(0))
    print(tag_name, tags.get_Item(tag_name))

    observed = [tag_name, len(shape.getTraces()), str(tags.get_Item(tag_name))]
    presentation.save(str(output / "access_ink.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_ink.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove Ink**

Delete an ink shape from the slide if one exists.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import Ink, License, Presentation, SaveFormat

license_path = os.environ.get("ASPOSE_LICENSE_PATH")
if license_path:
    try:
        License().setLicense(license_path)
    except jpype.JException:
        raise RuntimeError("Aspose.Slides rejected the configured license.") from None

output = ROOT / "output"
output.mkdir(exist_ok=True)

presentation = Presentation(str(ROOT / "fixtures/ink-tagged.pptx"))
try:
    slide = presentation.getSlides().get_Item(0)

    ink = None
    for shape in slide.getShapes():
        if isinstance(shape, Ink):
            ink = shape
            break

    if ink is not None:
        slide.getShapes().remove(ink)

    observed = sum(isinstance(shape, Ink) for shape in slide.getShapes())
    presentation.save(str(output / "remove_ink.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_ink.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
