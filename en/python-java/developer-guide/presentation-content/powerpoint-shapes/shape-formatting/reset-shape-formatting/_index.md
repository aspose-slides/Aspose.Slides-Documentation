---
title: Reset PowerPoint Placeholder Formatting in Python via Java
linktitle: Reset Placeholder Formatting
type: docs
weight: 60
url: /python-java/reset-shape-formatting/
keywords:
- reset shape formatting
- slide placeholders
- slide layout
- reset slide
- PowerPoint
- OpenDocument
- PPTX
- Python
- Java
- Aspose.Slides
description: "Restore the position, size, and formatting of PowerPoint slide placeholders from their layout with Aspose.Slides for Python via Java."
---

## **Overview**

When several slides use the same layout, their titles can still drift out of alignment if someone moves or resizes individual title placeholders. Aspose.Slides for Python via Java can restore each placeholder’s position, size, and formatting from the layout assigned to its slide. Slides that use different layouts keep their respective designs.

Before you reset a slide, check which elements are linked to the layout. A title placeholder follows the layout when you reset the slide. A text box added manually stays where it is, even if it looks like a title. If some slides have intentional formatting changes, reset only the slides you want to restore.

## **Reset Formatting**

Use [Slide.reset](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#reset) to restore the position, size, and formatting of slide placeholders from their corresponding layout placeholders. This example requires a presentation named `sample.pptx` with a layout-linked title placeholder and a manually added rectangle and resets every slide before saving. Shapes without corresponding layout placeholders are not reset.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation("sample.pptx")
try:

    for slide in presentation.getSlides():
        slide.reset()

    presentation.save("reset_formatting.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Open `reset_formatting.pptx` and compare it with the original. The title returns to its layout position, and the rectangle stays where you placed it.

## **FAQ**

**Can I reset just one slide?**

Yes. Call [Slide.reset](https://reference.aspose.com/slides/python-java/aspose.slides/slide/#reset) on the target slide instead of looping over all slides.

**Can I save a set of custom shape styles to a separate file for reuse in other presentations?**

Yes. Store sample shapes with the desired styles in a template slide deck or a .POTX template file. When creating a new presentation, open the template, clone the styled shapes you need, and reapply their formatting wherever required.
