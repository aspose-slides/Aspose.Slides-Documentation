---
title: Reset PowerPoint Placeholder Formatting in Python
linktitle: Reset Placeholder Formatting
type: docs
weight: 60
url: /python-net/reset-shape-formatting/
keywords:
- reset shape formatting
- slide placeholders
- slide layout
- reset slide
- PowerPoint
- OpenDocument
- PPTX
- Python
- Aspose.Slides
description: "Restore the position, size, and formatting of PowerPoint slide placeholders from their layout in Python with Aspose.Slides for Python via .NET."
---

## **Overview**

When several slides use the same layout, their titles can still drift out of alignment if someone moves or resizes individual title placeholders. Aspose.Slides for Python via .NET can restore each placeholder’s position, size, and formatting from the layout assigned to its slide. Slides that use different layouts keep their respective designs.

Before you reset a slide, check which elements are linked to the layout. A title placeholder follows the layout when you reset the slide. A text box added manually stays where it is, even if it looks like a title. If some slides have intentional formatting changes, reset only the slides you want to restore.

## **Reset Formatting**

Use [Slide.reset](https://reference.aspose.com/slides/python-net/aspose.slides/slide/reset/) to restore the position, size, and formatting of slide placeholders from their corresponding layout placeholders. This example resets every slide before saving. To try it, move a title placeholder and add a rectangle to the same slide in `sample.pptx`. Shapes without corresponding layout placeholders are not reset.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:

    for slide in presentation.slides:
        slide.reset()

    presentation.save("reset_formatting.pptx", slides.export.SaveFormat.PPTX)
```

Open `reset_formatting.pptx` and compare it with the original. The title returns to its layout position, and the rectangle stays where you placed it.

## **FAQ**

**Can I reset just one slide?**

Yes. Call [Slide.reset](https://reference.aspose.com/slides/python-net/aspose.slides/slide/reset/) on the target slide instead of looping over all slides.

**Can I save a set of custom shape styles to a separate file for reuse in other presentations?**

Yes. Store sample shapes with the desired styles in a template slide deck or a .POTX template file. When creating a new presentation, open the template, clone the styled shapes you need, and reapply their formatting wherever required.
