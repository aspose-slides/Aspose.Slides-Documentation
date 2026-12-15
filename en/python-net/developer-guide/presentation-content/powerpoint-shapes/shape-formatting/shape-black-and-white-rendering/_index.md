---
title: Control Black-and-White Rendering of PowerPoint Shapes in Python
linktitle: Black-and-White Rendering
type: docs
weight: 50
url: /python-net/shape-black-and-white-rendering/
keywords:
- black-and-white rendering
- grayscale
- shape color
- printing
- PowerPoint
- OpenDocument
- PPTX
- Python
- Aspose.Slides
description: "Choose how individual shapes appear in black-and-white PowerPoint output while preserving their original colors with Aspose.Slides for Python via .NET."
---

## **Overview**

Colors that are easy to distinguish on screen can look nearly identical in a black-and-white printout. For example, two adjacent shapes in a diagram may lose their visual distinction when both fills convert to the same shade of gray.

With Aspose.Slides for Python via .NET, you can specify how each shape should appear in black-and-white output. You might give one shape a light gray fill, render the other in black, and hide a decorative element. These choices leave the color slide intact. To check the result, open the saved presentation in PowerPoint and switch to black-and-white view.

## **Control Black-and-White Rendering for Shapes**

The [Shape.black_white_mode](https://reference.aspose.com/slides/python-net/aspose.slides/shape/black_white_mode/) property specifies how an individual shape is rendered when a presentation is viewed or processed in black-and-white mode. It does not enable black-and-white display by itself, and it does not change the shape's fill, line, or other formatting in normal color mode.

Use a value from the [BlackWhiteMode](https://reference.aspose.com/slides/python-net/aspose.slides/blackwhitemode/) enumeration to select the desired behavior. For example, `AUTOMATIC` lets the rendering application choose the conversion, `GRAY` and `LIGHT_GRAY` use gray coloring, `BLACK_WHITE` uses only black and white, `BLACK` and `WHITE` force a single color, `COLOR` preserves normal coloring, and `HIDDEN` omits the shape in black-and-white mode. `NOT_DEFINED` means that no shape-level mode is assigned.

This example creates an orange rectangle and sets [Shape.black_white_mode](https://reference.aspose.com/slides/python-net/aspose.slides/shape/black_white_mode/) to gray. The saved shape retains its orange fill for normal color display and requests gray coloring from applications that honor black-and-white display settings:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 50, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.black_white_mode = slides.BlackWhiteMode.GRAY

    presentation.save("shape_black_white_mode.pptx", slides.export.SaveFormat.PPTX)
```

In normal color mode, the rectangle retains its orange fill. In a black-and-white display workflow, it uses gray coloring because its mode is set to `GRAY`. This lets you preserve a full-color slide while defining a distinct appearance for printing, previewing, or other workflows that honor the presentation's black-and-white display settings.

## **FAQ**

**Can I hide a shape only in black-and-white view?**

Yes. Choose `HIDDEN` for that shape. It stays visible in color view.

**Does this setting select the conversion algorithm for a monochrome TIFF?**

No. Choose the conversion algorithm when you [export the presentation to TIFF](/slides/python-net/convert-powerpoint-to-tiff/).
