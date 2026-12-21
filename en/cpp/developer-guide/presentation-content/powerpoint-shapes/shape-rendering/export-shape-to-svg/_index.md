---
title: Export PowerPoint Shapes to SVG in C++
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /cpp/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- C++
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or stream in C++ with Aspose.Slides for C++."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for C++. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/cpp/shape-thumbnails/) instead.

## **Export a Shape to SVG**

[WriteAsSvg](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/writeassvg/) writes one shape's rendered content to a stream. The result contains the shape, not the entire slide background or neighboring shapes.

The example opens `input.pptx`, selects the first shape in slide 1's [Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_shapes/) collection, and calls [IShape::WriteAsSvg](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/writeassvg/) to save it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <system/console.h>
#include <system/io/file.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"input.pptx");
auto slide = presentation->get_Slide(0);

if (slide->get_Shapes()->get_Count() == 0)
{
    Console::WriteLine(u"Slide 1 does not contain a shape to export.");
}
else
{
    auto shape = slide->get_Shape(0);
    auto svgStream = File::Create(u"shape.svg");
    shape->WriteAsSvg(svgStream);
    svgStream->Close();
}

presentation->Dispose();
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/cpp/render-a-slide-as-an-svg-image/). The caller owns the stream and must close or dispose of it.

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/cpp/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Pass a writable memory stream to the same method. To read the SVG from that stream, reset its position to the beginning after the export.
