---
title: Export PowerPoint Shapes to SVG in .NET
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /net/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- .NET
- C#
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or stream in C# with Aspose.Slides for .NET."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for .NET. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/net/create-shape-thumbnails/) instead.

## **Export a Shape to SVG**

[WriteAsSvg](https://reference.aspose.com/slides/net/aspose.slides/ishape/writeassvg/) writes one shape's rendered content to a stream. The result contains the shape, not the entire slide background or neighboring shapes.

The example opens `input.pptx`, selects the first shape in the slide's [Shapes](https://reference.aspose.com/slides/net/aspose.slides/baseslide/shapes/) collection, and calls [IShape.WriteAsSvg](https://reference.aspose.com/slides/net/aspose.slides/ishape/writeassvg/) to save it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0)
{
    Console.WriteLine("Slide 1 does not contain a shape to export.");
}
else
{
    var shape = slide.Shapes[0];
    using var svgStream = File.Create("shape.svg");
    shape.WriteAsSvg(svgStream);
}
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/net/render-a-slide-as-an-svg-image/). The caller owns the stream and must dispose it.

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/net/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Pass a writable memory stream to the same method. To read the SVG from that stream, reset its position to the beginning after the export.
