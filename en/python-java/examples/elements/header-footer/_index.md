---
title: Header and Footer
type: docs
weight: 220
url: /python-java/examples/elements/header-footer/
keywords:
- code example
- header
- footer
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Control slide headers and footers with Aspose.Slides for Python via Java: add dates, slide numbers, and custom text in PPT, PPTX, and ODP presentations."
---

This article demonstrates how to add footers and update date and time placeholders using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Footer**

Add text to the footer area of a slide and make it visible.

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
    slide.getHeaderFooterManager().setFooterVisibility(True)
    slide.getHeaderFooterManager().setFooterText("My footer")

    observed = slide.getHeaderFooterManager().isFooterVisible()
    presentation.save(str(output / "add_a_footer.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_footer.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Update Date and Time**

Modify the date and time placeholder on a slide.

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
    slide.getHeaderFooterManager().setDateTimeVisibility(True)
    slide.getHeaderFooterManager().setDateTimeText("01/01/2024")

    observed = slide.getHeaderFooterManager().isDateTimeVisible()
    presentation.save(str(output / "update_date_and_time.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "update_date_and_time.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
