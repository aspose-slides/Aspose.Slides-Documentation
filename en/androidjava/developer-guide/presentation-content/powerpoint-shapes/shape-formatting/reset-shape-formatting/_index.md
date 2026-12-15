---
title: Reset PowerPoint Placeholder Formatting on Android
linktitle: Reset Placeholder Formatting
type: docs
weight: 60
url: /androidjava/reset-shape-formatting/
keywords:
- reset shape formatting
- slide placeholders
- slide layout
- reset slide
- PowerPoint
- OpenDocument
- PPTX
- Android
- Java
- Aspose.Slides
description: "Restore the position, size, and formatting of PowerPoint slide placeholders from their layout with Aspose.Slides for Android via Java."
---

## **Overview**

When several slides use the same layout, their titles can still drift out of alignment if someone moves or resizes individual title placeholders. Aspose.Slides for Android via Java can restore each placeholder’s position, size, and formatting from the layout assigned to its slide. Slides that use different layouts keep their respective designs.

Before you reset a slide, check which elements are linked to the layout. A title placeholder follows the layout when you reset the slide. A text box added manually stays where it is, even if it looks like a title. If some slides have intentional formatting changes, reset only the slides you want to restore.

## **Reset Formatting**

Use [ISlide.reset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#reset--) to restore the position, size, and formatting of slide placeholders from their corresponding layout placeholders. This example requires an existing presentation with layout-linked placeholders and resets every slide before saving. Shapes without corresponding layout placeholders are not reset.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {

    for (ISlide slide : presentation.getSlides()) {
        slide.reset();
    }

    presentation.save("reset_formatting.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Open `reset_formatting.pptx` and compare it with the original. The title returns to its layout position, and the rectangle stays where you placed it.

## **FAQ**

**Can I reset just one slide?**

Yes. Call [ISlide.reset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#reset--) on the target slide instead of looping over all slides.

**Can I save a set of custom shape styles to a separate file for reuse in other presentations?**

Yes. Store sample shapes with the desired styles in a template slide deck or a .POTX template file. When creating a new presentation, open the template, clone the styled shapes you need, and reapply their formatting wherever required.
