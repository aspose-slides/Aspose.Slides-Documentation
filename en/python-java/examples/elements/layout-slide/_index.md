---
title: Layout Slide
type: docs
weight: 20
url: /python-java/examples/elements/layout-slide/
keywords:
- code example
- layout slide
- add layout slide
- access layout slide
- remove layout slide
- unused layout slide
- clone layout slide
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Manage layout slides with Aspose.Slides for Python via Java: add, access, remove, clean up, and clone layouts in PowerPoint and OpenDocument presentations."
---

This article demonstrates how to work with **layout slides** using Aspose.Slides for Python via Java. A layout slide defines the design and formatting inherited by normal slides. You can add, access, clone, and remove layout slides, as well as clean up unused ones to reduce presentation size.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Layout Slide**

Create a custom layout slide to define reusable formatting. The following example adds a text box to a new layout and then creates two slides that use it.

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
    master_slide = presentation.getMasters().get_Item(0)

    # Create a layout slide with a blank layout type and a custom name.
    layout_slide = presentation.getLayoutSlides().add(master_slide, SlideLayoutType.Blank, "Main layout")

    # Add a text box to the layout slide.
    layout_text_box = layout_slide.getShapes().addAutoShape(ShapeType.Rectangle, 75, 75, 150, 150)
    layout_text_box.getTextFrame().setText("Layout Slide Text")

    # Add two slides that inherit the text from the layout.
    presentation.getSlides().addEmptySlide(layout_slide)
    presentation.getSlides().addEmptySlide(layout_slide)

    observed = [str(presentation.getSlides().get_Item(i).getLayoutSlide().getName()) for i in (1, 2)]
    presentation.save(str(output / "add_a_layout_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_layout_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

> 💡 **Note 1:** Layout slides act as templates for individual slides. You can define common elements once and reuse them across many slides.

> 💡 **Note 2:** When you add shapes or text to a layout slide, all slides based on that layout display the shared content automatically.
> The screenshot below shows two slides that inherit a text box from the same layout slide.

![Slides Inheriting Layout Content](layout-slide-result.png)

## **Access a Layout Slide**

Access layout slides by index or by layout type, such as blank, title, or section header.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, SlideLayoutType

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
    # Access a layout slide by index.
    first_layout_slide = presentation.getLayoutSlides().get_Item(0)

    # Access a layout slide by type.
    blank_layout_slide = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank)

    observed = [first_layout_slide is not None, blank_layout_slide.getLayoutType() == SlideLayoutType.Blank]
    presentation.save(str(output / "access_a_layout_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_layout_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Layout Slide**

Remove a specific layout slide when it is no longer needed.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, SlideLayoutType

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
    master_slide = presentation.getMasters().get_Item(0)
    layout_slide = presentation.getLayoutSlides().add(master_slide, SlideLayoutType.Blank, "Temporary layout")

    presentation.getLayoutSlides().remove(layout_slide)

    observed = "Temporary layout" in [str(item.getName()) for item in presentation.getLayoutSlides()]
    presentation.save(str(output / "remove_a_layout_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_layout_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove Unused Layout Slides**

Remove layout slides that are not used by any normal slide to reduce the presentation size.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, SlideLayoutType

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
    master = presentation.getMasters().get_Item(0)
    presentation.getLayoutSlides().add(master, SlideLayoutType.Custom, "Unused layout")
    presentation.getLayoutSlides().removeUnused()

    observed = ["Unused layout" in [str(item.getName()) for item in presentation.getLayoutSlides()], presentation.getSlides().size()]
    presentation.save(str(output / "remove_unused_layout_slides.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_unused_layout_slides.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Clone a Layout Slide**

Duplicate a layout slide and add the copy to the end of the layout slide collection.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import License, Presentation, SaveFormat, SlideLayoutType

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
    master_slide = presentation.getMasters().get_Item(0)
    source_layout_slide = presentation.getLayoutSlides().add(master_slide, SlideLayoutType.Blank, "Source layout")

    cloned_layout_slide = presentation.getLayoutSlides().addClone(source_layout_slide)
    cloned_layout_slide.setName("Cloned layout")

    observed = [str(cloned_layout_slide.getName()), cloned_layout_slide.getLayoutType() == SlideLayoutType.Blank]
    presentation.save(str(output / "clone_a_layout_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "clone_a_layout_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

> ✅ **Summary:** Layout slides help maintain consistent formatting across a presentation. Aspose.Slides lets you create, manage, reuse, and clean up layouts as needed.
