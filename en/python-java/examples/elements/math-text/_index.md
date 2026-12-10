---
title: Math Text
type: docs
weight: 160
url: /python-java/examples/elements/math-text/
keywords:
- code example
- mathematical text
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Explore Aspose.Slides for Python via Java mathematical text examples: create and format equations, fractions, matrices, and symbols in PPT, PPTX, and ODP presentations."
---

This article demonstrates working with mathematical text shapes and formatting equations using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add Math Text**

Create a math shape containing a fraction and the Pythagorean formula.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, MathBlock, MathematicalText, Presentation, SaveFormat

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

    # Add a math shape to the slide.
    math_shape = slide.getShapes().addMathShape(0, 0, 720, 150)

    # Access the math paragraph.
    paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0)
    text_portion = paragraph.getPortions().get_Item(0)
    math_paragraph = text_portion.getMathParagraph()

    # Add a simple fraction: x / y.
    fraction = MathematicalText("x").divide("y")
    math_paragraph.add(MathBlock(fraction))

    # Add equation: c² = a² + b².
    math_block = MathematicalText("c").setSuperscript("2").join("=").join(MathematicalText("a").setSuperscript("2")).join("+").join(MathematicalText("b").setSuperscript("2"))
    math_paragraph.add(math_block)

    observed = math_paragraph.getCount()
    presentation.save(str(output / "add_math_text.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_math_text.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Access Math Text**

Locate a shape that contains a math paragraph on the slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import AutoShape, License, MathBlock, MathPortion, MathematicalText, Presentation, SaveFormat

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

    # Add a math shape that can be found below.
    created_math_shape = slide.getShapes().addMathShape(50, 50, 100, 50)
    created_paragraph = created_math_shape.getTextFrame().getParagraphs().get_Item(0)
    created_portion = created_paragraph.getPortions().get_Item(0)
    created_math_paragraph = created_portion.getMathParagraph()
    created_fraction = MathematicalText("x").divide("y")
    created_math_paragraph.add(MathBlock(created_fraction))

    # Find the first shape that contains a math paragraph.
    math_shape = None
    for shape in slide.getShapes():
        if isinstance(shape, AutoShape):
            text_frame = shape.getTextFrame()
            if text_frame is not None:
                has_math = False
                for paragraph in text_frame.getParagraphs():
                    for portion in paragraph.getPortions():
                        if isinstance(portion, MathPortion):
                            has_math = True
                            break
                    if has_math:
                        break
                if has_math:
                    math_shape = shape
                    break

    if math_shape is not None:
        paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0)
        text_portion = paragraph.getPortions().get_Item(0)
        math_paragraph = text_portion.getMathParagraph()

        # Example: create a fraction (not added here).
        fraction = MathematicalText("x").divide("y")

        # Use math_paragraph or fraction as needed.

    observed = math_paragraph.getCount()
    presentation.save(str(output / "access_math_text.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_math_text.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove Math Text**

Delete a math shape from the slide.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, MathBlock, MathematicalText, Presentation, SaveFormat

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

    math_shape = slide.getShapes().addMathShape(50, 50, 100, 50)

    paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0)
    text_portion = paragraph.getPortions().get_Item(0)
    math_paragraph = text_portion.getMathParagraph()
    fraction = MathematicalText("x").divide("y")
    math_paragraph.add(MathBlock(fraction))

    # Remove the math shape.
    slide.getShapes().remove(math_shape)

    observed = slide.getShapes().size()
    presentation.save(str(output / "remove_math_text.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_math_text.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Format Math Text**

Set font properties for a math portion.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, MathBlock, MathematicalText, Presentation, SaveFormat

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

    math_shape = slide.getShapes().addMathShape(50, 50, 100, 50)
    paragraph = math_shape.getTextFrame().getParagraphs().get_Item(0)
    text_portion = paragraph.getPortions().get_Item(0)
    math_paragraph = text_portion.getMathParagraph()
    fraction = MathematicalText("x").divide("y")
    math_paragraph.add(MathBlock(fraction))

    paragraph.getParagraphFormat().getDefaultPortionFormat().setFontHeight(20)
    text_portion.getPortionFormat().setFontHeight(20)

    observed = [math_paragraph.getCount(), float(text_portion.getPortionFormat().getFontHeight())]
    presentation.save(str(output / "format_math_text.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "format_math_text.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
