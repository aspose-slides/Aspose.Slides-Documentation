---
title: Export PowerPoint Shapes to SVG in Python via Java
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /python-java/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- Python
- Java
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or a byte array with Aspose.Slides for Python via Java."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for Python via Java. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/python-java/create-shape-thumbnails/) instead.

## **Export a Shape to SVG**

[writeAsSvgToBytes](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#writeAsSvgToBytes) returns one shape's rendered content as a Java byte array. The SVG includes only the selected shape and excludes the slide background and neighboring shapes.

The example opens `input.pptx`, selects the first shape in the collection returned by [getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getShapes) on slide 1, and calls [Shape.writeAsSvgToBytes](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#writeAsSvgToBytes) to render it. It converts the array to Python `bytes` and saves it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation
from pathlib import Path

presentation = Presentation("input.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 does not contain a shape to export.")
    else:
        shape = slide.getShapes().get_Item(0)
        svg_data = shape.writeAsSvgToBytes()
        svg_bytes = bytes(svg_data)

        try:
            Path("shape.svg").write_bytes(svg_bytes)
        except OSError as exception:
            print(f"The SVG file could not be written: {exception}")
finally:
    presentation.dispose()
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/python-java/render-a-slide-as-an-svg-image/).

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/python-java/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Use `svg_bytes` directly and skip the call to `Path.write_bytes`.
