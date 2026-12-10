---
title: OLE Object
type: docs
weight: 210
url: /python-java/examples/elements/ole-object/
keywords:
- code example
- OLE object
- add OLE object
- access OLE object
- remove OLE object
- update OLE object
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Python via Java to add, access, remove, and update OLE objects in PowerPoint and OpenDocument presentations."
---

This article demonstrates how to embed a file as an OLE object and update its data using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add an OLE Object**

Embed a PDF file into the presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, OleEmbeddedDataInfo, Presentation, SaveFormat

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

    pdf_data = (ROOT / "fixtures/sample.pdf").read_bytes()
    java_pdf_data = jpype.JArray(jpype.JByte)(pdf_data)
    data_info = OleEmbeddedDataInfo(java_pdf_data, "pdf")
    ole_frame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, data_info)

    observed = bytes(ole_frame.getEmbeddedData().getEmbeddedFileData()) == pdf_data
    presentation.save(str(output / "add_an_ole_object.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_an_ole_object.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access an OLE Object**

Retrieve the first OLE object frame on a slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat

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

    pdf_data = (ROOT / "fixtures/sample.pdf").read_bytes()
    java_pdf_data = jpype.JArray(jpype.JByte)(pdf_data)
    data_info = OleEmbeddedDataInfo(java_pdf_data, "pdf")
    slide.getShapes().addOleObjectFrame(20, 20, 50, 50, data_info)

    first_ole_frame = None
    for shape in slide.getShapes():
        if isinstance(shape, OleObjectFrame):
            first_ole_frame = shape
            break

    if first_ole_frame is None:
        print("The slide contains no OLE object frames.")

    observed = bytes(first_ole_frame.getEmbeddedData().getEmbeddedFileData()) == pdf_data
    presentation.save(str(output / "access_an_ole_object.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_an_ole_object.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove an OLE Object**

Delete an embedded OLE object from the slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, OleEmbeddedDataInfo, Presentation, SaveFormat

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

    pdf_data = (ROOT / "fixtures/sample.pdf").read_bytes()
    java_pdf_data = jpype.JArray(jpype.JByte)(pdf_data)
    data_info = OleEmbeddedDataInfo(java_pdf_data, "pdf")
    ole_frame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, data_info)

    slide.getShapes().remove(ole_frame)

    observed = slide.getShapes().size()
    presentation.save(str(output / "remove_an_ole_object.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_an_ole_object.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Update OLE Object Data**

Replace the data embedded in an existing OLE object.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, OleEmbeddedDataInfo, Presentation, SaveFormat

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

    pdf_data = (ROOT / "fixtures/sample.pdf").read_bytes()
    java_pdf_data = jpype.JArray(jpype.JByte)(pdf_data)
    data_info = OleEmbeddedDataInfo(java_pdf_data, "pdf")
    ole_frame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, data_info)

    new_data = (ROOT / "fixtures/picture.png").read_bytes()
    java_new_data = jpype.JArray(jpype.JByte)(new_data)
    new_data_info = OleEmbeddedDataInfo(java_new_data, "png")
    ole_frame.setEmbeddedData(new_data_info)

    observed = bytes(ole_frame.getEmbeddedData().getEmbeddedFileData()) == new_data
    presentation.save(str(output / "update_ole_object_data.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "update_ole_object_data.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
