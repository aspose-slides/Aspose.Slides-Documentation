---
title: Text Box
type: docs
weight: 40
url: /python-java/examples/elements/text-box/
keywords:
- code example
- textbox
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Work with text boxes in Aspose.Slides for Python via Java: add, format, find, and remove text in PowerPoint and OpenDocument presentations."
---

In **Aspose.Slides for Python via Java**, a text box is an auto shape that contains text. Nearly any shape can contain text, but a typical text box has no fill or border and displays only text.

This guide explains how to add, access, and remove text boxes programmatically.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Text Box**

Create a rectangle, remove its fill and border, and assign formatted text.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import FillType, License, Presentation, SaveFormat, ShapeType
from java.awt import Color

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

    # Create a rectangle shape.
    text_box = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 75, 150, 100)

    # Remove the fill and border to display only text.
    text_box.getFillFormat().setFillType(FillType.NoFill)
    text_box.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    # Set the default text formatting.
    paragraph = text_box.getTextFrame().getParagraphs().get_Item(0)
    text_format = paragraph.getParagraphFormat().getDefaultPortionFormat()
    text_format.getFillFormat().setFillType(FillType.Solid)
    text_format.getFillFormat().getSolidFillColor().setColor(Color.BLACK)

    text_box.getTextFrame().setText("Some text...")

    observed = [text_box.getFillFormat().getFillType() == FillType.NoFill, text_box.getLineFormat().getFillFormat().getFillType() == FillType.NoFill]
    presentation.save(str(output / "add_a_text_box.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_text_box.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access Text Boxes by Content**

Add a sample text box, then find shapes whose text contains the keyword "Slide".

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import AutoShape, FillType, License, Presentation, SaveFormat, ShapeType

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
    text_box = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 75, 150, 100)
    text_box.getFillFormat().setFillType(FillType.NoFill)
    text_box.getLineFormat().getFillFormat().setFillType(FillType.NoFill)
    text_box.setName("Target box")
    text_box.getTextFrame().setText("Slide notes")
    keep = slide.getShapes().addAutoShape(ShapeType.Rectangle, 220, 75, 150, 100)
    keep.setName("Keep box")
    keep.getTextFrame().setText("Quarterly summary")

    matches = []
    for index in range(slide.getShapes().size()):
        shape = slide.getShapes().get_Item(index)
        if isinstance(shape, AutoShape):
            text_frame = shape.getTextFrame()
            if text_frame is not None and "Slide" in str(text_frame.getText()):
                # Use the matching text box.
                matches.append(str(shape.getName()))
                print(text_frame.getText())

    observed = matches
    presentation.save(str(output / "access_text_boxes_by_content.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_text_boxes_by_content.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove Text Boxes by Content**

Find and delete text boxes on the first slide that contain a specific keyword.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import AutoShape, FillType, License, Presentation, SaveFormat, ShapeType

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
    text_box = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 75, 150, 100)
    text_box.getFillFormat().setFillType(FillType.NoFill)
    text_box.getLineFormat().getFillFormat().setFillType(FillType.NoFill)
    text_box.setName("Target box")
    text_box.getTextFrame().setText("Slide notes")
    keep = slide.getShapes().addAutoShape(ShapeType.Rectangle, 220, 75, 150, 100)
    keep.setName("Keep box")
    keep.getTextFrame().setText("Quarterly summary")

    shapes_to_remove = []
    for index in range(slide.getShapes().size()):
        shape = slide.getShapes().get_Item(index)
        if isinstance(shape, AutoShape):
            text_frame = shape.getTextFrame()
            if text_frame is not None and "Slide" in str(text_frame.getText()):
                shapes_to_remove.append(shape)

    for shape in shapes_to_remove:
        slide.getShapes().remove(shape)

    observed = [str(shape.getName()) for shape in slide.getShapes()]
    presentation.save(str(output / "remove_text_boxes_by_content.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_text_boxes_by_content.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

{{% alert color="success" title="Tip" %}}
Collect matching shapes in a separate list before removing them to avoid modifying the shape collection during iteration.
{{% /alert %}}
