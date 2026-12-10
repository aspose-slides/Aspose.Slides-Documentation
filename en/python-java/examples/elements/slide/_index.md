---
title: Slide
type: docs
weight: 10
url: /python-java/examples/elements/slide/
keywords:
- code example
- slide
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Manage slides in Aspose.Slides for Python via Java: add, access, clone, reorder, and remove slides with Python code examples for PowerPoint and OpenDocument presentations."
---

This article provides examples that demonstrate how to add, access, clone, reorder, and remove slides using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Slide**

To add a new slide, first select a layout. This example uses a blank layout to add an empty slide to the presentation.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, ShapeType, SlideLayoutType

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
    blank_layout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank)

    presentation.getSlides().addEmptySlide(blank_layout)

    observed = [presentation.getSlides().size(), presentation.getSlides().get_Item(1).getLayoutSlide().getLayoutType() == SlideLayoutType.Blank]
    presentation.save(str(output / "add_a_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

{{% alert color="info" title="Note" %}}
Each slide layout is derived from a master slide, which defines the overall design and placeholder structure. The image below illustrates how master slides and their associated layouts are organized in PowerPoint.
{{% /alert %}}

![Master and Layout Relationship](master-layout-slide.png)

## **Access Slides by Index**

Access slides using their zero-based index, or find a slide's index based on a reference. This is useful for iterating through or modifying specific slides.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, ShapeType, SlideLayoutType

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
    # Add another empty slide.
    blank_layout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank)
    presentation.getSlides().addEmptySlide(blank_layout)

    # Access slides by index.
    first_slide = presentation.getSlides().get_Item(0)
    second_slide = presentation.getSlides().get_Item(1)

    # Get a slide's index from a reference, then access it by index.
    second_slide_index = presentation.getSlides().indexOf(second_slide)
    second_slide_by_index = presentation.getSlides().get_Item(second_slide_index)

    observed = [first_slide != second_slide, second_slide_index, second_slide == second_slide_by_index]
    presentation.save(str(output / "access_slides_by_index.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_slides_by_index.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Clone a Slide**

Clone an existing slide. The cloned slide is automatically added to the end of the slide collection.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, ShapeType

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
    first_slide = presentation.getSlides().get_Item(0)
    source_shape = first_slide.getShapes().addAutoShape(ShapeType.Ellipse, 20, 20, 100, 70)
    source_shape.setName("Clone source")

    cloned_slide = presentation.getSlides().addClone(first_slide)

    cloned_slide_index = presentation.getSlides().indexOf(cloned_slide)

    observed = [cloned_slide_index, str(cloned_slide.getShapes().get_Item(0).getName())]
    presentation.save(str(output / "clone_a_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "clone_a_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Reorder Slides**

Change the order of slides by moving one to a new index. This example moves a cloned slide to the first position.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, ShapeType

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
    first_slide = presentation.getSlides().get_Item(0)

    cloned_slide = presentation.getSlides().addClone(first_slide)
    marker = cloned_slide.getShapes().addAutoShape(ShapeType.Rectangle, 30, 30, 100, 70)
    marker.setName("Clone marker")

    presentation.getSlides().reorder(0, cloned_slide)

    observed = [presentation.getSlides().indexOf(cloned_slide), presentation.getSlides().indexOf(first_slide)]
    presentation.save(str(output / "reorder_slides.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "reorder_slides.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Slide**

Remove a slide by passing its reference to the slide collection. This example adds a second slide and then removes the original, leaving only the new one.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, ShapeType, SlideLayoutType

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
    blank_layout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank)
    second_slide = presentation.getSlides().addEmptySlide(blank_layout)

    first_slide = presentation.getSlides().get_Item(0)
    presentation.getSlides().remove(first_slide)

    observed = [presentation.getSlides().size(), presentation.getSlides().get_Item(0) == second_slide]
    presentation.save(str(output / "remove_a_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
