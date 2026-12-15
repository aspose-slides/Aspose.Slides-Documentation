---
title: Reset PowerPoint Placeholder Formatting in C++
linktitle: Reset Placeholder Formatting
type: docs
weight: 60
url: /cpp/reset-shape-formatting/
keywords:
- reset shape formatting
- slide placeholders
- slide layout
- reset slide
- PowerPoint
- OpenDocument
- PPTX
- C++
- Aspose.Slides
description: "Restore the position, size, and formatting of PowerPoint slide placeholders from their layout with Aspose.Slides for C++."
---

## **Overview**

When several slides use the same layout, their titles can still drift out of alignment if someone moves or resizes individual title placeholders. Aspose.Slides for C++ can restore each placeholder’s position, size, and formatting from the layout assigned to its slide. Slides that use different layouts keep their respective designs.

Before you reset a slide, check which elements are linked to the layout. A title placeholder follows the layout when you reset the slide. A text box added manually stays where it is, even if it looks like a title. If some slides have intentional formatting changes, reset only the slides you want to restore.

## **Reset Formatting**

Use [ISlide::Reset](https://reference.aspose.com/slides/cpp/aspose.slides/islide/reset/) to restore the position, size, and formatting of slide placeholders from their corresponding layout placeholders. This example requires an existing presentation with layout-linked placeholders and resets every slide before saving. Shapes without corresponding layout placeholders are not reset.

```cpp
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/enumerator_adapter.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

for (auto&& slide : IterateOver(presentation->get_Slides()))
{
    slide->Reset();
}

presentation->Save(u"reset_formatting.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Open `reset_formatting.pptx` and compare it with the original. The title returns to its layout position, and the rectangle stays where you placed it.

## **FAQ**

**Can I reset just one slide?**

Yes. Call [ISlide::Reset](https://reference.aspose.com/slides/cpp/aspose.slides/islide/reset/) on the target slide instead of looping over all slides.

**Can I save a set of custom shape styles to a separate file for reuse in other presentations?**

Yes. Store sample shapes with the desired styles in a template slide deck or a .POTX template file. When creating a new presentation, open the template, clone the styled shapes you need, and reapply their formatting wherever required.
