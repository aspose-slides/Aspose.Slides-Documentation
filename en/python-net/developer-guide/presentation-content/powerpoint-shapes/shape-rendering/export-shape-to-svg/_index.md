---
title: Export PowerPoint Shapes to SVG in Python
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /python-net/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- Python
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or stream in Python with Aspose.Slides for Python via .NET."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for Python via .NET. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/python-net/create-shape-thumbnails/) instead.

## **Export a Shape to SVG**

[Shape.write_as_svg](https://reference.aspose.com/slides/python-net/aspose.slides/shape/write_as_svg/) writes one shape's rendered content to a stream. The result contains the shape, not the entire slide background or neighboring shapes.

The example opens `input.pptx`, selects the first shape in the slide's [Slide.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/slide/shapes/) collection, and calls [Shape.write_as_svg](https://reference.aspose.com/slides/python-net/aspose.slides/shape/write_as_svg/) to save it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    if len(slide.shapes) == 0:
        print("Slide 1 does not contain a shape to export.")
    else:
        shape = slide.shapes[0]
        with open("shape.svg", "wb") as svg_stream:
            shape.write_as_svg(svg_stream)
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/python-net/render-a-slide-as-an-svg-image/). The caller owns the stream and must close it.

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/python-net/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Pass a writable memory stream to the same method. To read the SVG from that stream, reset its position to the beginning after the export.
