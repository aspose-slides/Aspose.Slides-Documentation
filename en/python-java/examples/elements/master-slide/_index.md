---
title: Master Slide
type: docs
weight: 30
url: /python-java/examples/elements/master-slide/
keywords:
- code example
- master slide
- add master slide
- access master slide
- remove master slide
- unused master slide
- PowerPoint
- OpenDocument
- presentation
- Python
- Java
- Aspose.Slides
description: "Manage master slides with Aspose.Slides for Python via Java: create, access, remove, and clean up masters in PowerPoint and OpenDocument presentations."
---

Master slides form the top level of the slide inheritance hierarchy in PowerPoint. A **master slide** defines common design elements such as backgrounds, logos, and text formatting. **Layout slides** inherit from master slides, and **normal slides** inherit from layout slides.

This article demonstrates how to create, modify, and manage master slides using **Aspose.Slides for Python via Java**.

[Download the complete Python project](example.zip) and extract it into a writable folder. Install the pinned requirements as shown in the [Python via Java setup guide](/slides/python-java/examples/getting-started/).

Run `run_all.py` with the virtual environment's Python to run every example. Each script also runs by itself and writes its result under `output/`.

## **Add a Master Slide**

This example shows how to create a new master slide by cloning the default one. It then adds a company name banner to all slides through layout inheritance.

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
    # Clone the default master slide.
    default_master_slide = presentation.getMasters().get_Item(0)
    new_master_slide = presentation.getMasters().addClone(default_master_slide)
    new_master_slide.setName("Company master")

    # Add a banner with the company name to the top of the master slide.
    text_box = new_master_slide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 720, 25)
    text_box.getTextFrame().setText("Company Name")
    paragraph = text_box.getTextFrame().getParagraphs().get_Item(0)
    paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().setFillType(FillType.Solid)
    paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK)
    text_box.getFillFormat().setFillType(FillType.NoFill)

    # Assign the new master slide to a layout slide.
    layout_slide = presentation.getLayoutSlides().get_Item(0)
    layout_slide.setMasterSlide(new_master_slide)

    # Assign the layout slide to the first slide in the presentation.
    presentation.getSlides().get_Item(0).setLayoutSlide(layout_slide)

    observed = str(presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide().getName())
    presentation.save(str(output / "add_a_master_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "add_a_master_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

{{% alert color="info" title="Note" %}}
Master slides provide a way to apply consistent branding or shared design elements across all slides. Changes made to a master are automatically reflected on dependent layout and normal slides.
{{% /alert %}}

{{% alert color="info" title="Note" %}}
Shapes and formatting added to a master slide are inherited by layout slides and, in turn, by all normal slides that use those layouts. The image below illustrates how a text box added to a master slide is automatically rendered on the final slide.
{{% /alert %}}

![Master Inheritance Example](master-slide-banner.png)

## **Access a Master Slide**

You can access master slides through the presentation's master collection. This example retrieves the first master slide and changes its background type.

```python
import json
import os
from pathlib import Path

import jpype
import asposeslides

ROOT = Path(__file__).resolve().parent

if not jpype.isJVMStarted():
    jpype.startJVM("-Djava.awt.headless=true")

from asposeslides.api import BackgroundType, License, Presentation, SaveFormat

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
    first_master_slide = presentation.getMasters().get_Item(0)
    first_master_slide.getBackground().setType(BackgroundType.OwnBackground)

    observed = first_master_slide.getBackground().getType() == BackgroundType.OwnBackground
    presentation.save(str(output / "access_a_master_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "access_a_master_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove a Master Slide**

Remove an unused master and retain the master used by the slide.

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
    active_master = presentation.getMasters().get_Item(0)
    presentation.getMasters().addClone(active_master)
    presentation.getMasters().removeAt(1)

    observed = [presentation.getMasters().size(), presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide() == active_master]
    presentation.save(str(output / "remove_a_master_slide.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_a_master_slide.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```

## **Remove Unused Master Slides**

Some presentations contain master slides that are not in use. Removing these slides can help reduce the file size.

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
    default_master_slide = presentation.getMasters().get_Item(0)
    presentation.getMasters().addClone(default_master_slide)

    # Remove all unused master slides, including those marked as Preserve.
    presentation.getMasters().removeUnused(True)

    observed = presentation.getMasters().size()
    presentation.save(str(output / "remove_unused_master_slides.pptx"), SaveFormat.Pptx)
finally:
    presentation.dispose()

(output / "remove_unused_master_slides.json").write_text(json.dumps({"observed": observed}, ensure_ascii=False) + "\n", encoding="utf-8")
```
