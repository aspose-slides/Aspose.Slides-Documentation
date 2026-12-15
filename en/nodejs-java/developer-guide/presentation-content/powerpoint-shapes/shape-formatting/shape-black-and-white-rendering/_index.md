---
title: Control Black-and-White Rendering of PowerPoint Shapes in JavaScript
linktitle: Black-and-White Rendering
type: docs
weight: 50
url: /nodejs-java/shape-black-and-white-rendering/
keywords:
- black-and-white rendering
- grayscale
- shape color
- printing
- PowerPoint
- OpenDocument
- PPTX
- Node.js
- JavaScript
- Aspose.Slides
description: "Choose how individual shapes appear in black-and-white PowerPoint output while preserving their original colors with Aspose.Slides for Node.js via Java."
---

## **Overview**

Colors that are easy to distinguish on screen can look nearly identical in a black-and-white printout. For example, two adjacent shapes in a diagram may lose their visual distinction when both fills convert to the same shade of gray.

With Aspose.Slides for Node.js via Java, you can specify how each shape should appear in black-and-white output. You might give one shape a light gray fill, render the other in black, and hide a decorative element. These choices leave the color slide intact. To check the result, open the saved presentation in PowerPoint and switch to black-and-white view.

## **Control Black-and-White Rendering for Shapes**

The [Shape.setBlackWhiteMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#setBlackWhiteMode) method specifies how an individual shape is rendered when a presentation is viewed or processed in black-and-white mode. It does not enable black-and-white display by itself, and it does not change the shape's fill, line, or other formatting in normal color mode.

Use a value from the [BlackWhiteMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/blackwhitemode/) class to select the desired behavior. For example, `Automatic` lets the rendering application choose the conversion, `Gray` and `LightGray` use gray coloring, `BlackWhite` uses only black and white, `Black` and `White` force a single color, `Color` preserves normal coloring, and `Hidden` omits the shape in black-and-white mode. `NotDefined` means that no shape-level mode is assigned.

This example creates an orange rectangle and uses [Shape.setBlackWhiteMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#setBlackWhiteMode) to set the mode to gray. The saved shape retains its orange fill for normal color display and requests gray coloring from applications that honor black-and-white display settings:

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

let presentation = new aspose.slides.Presentation();
try {
    let slide = presentation.getSlides().get_Item(0);

    let shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 50, 50, 200, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 255, 165, 0));
    shape.setBlackWhiteMode(java.newByte(aspose.slides.BlackWhiteMode.Gray));

    presentation.save("shape_black_white_mode.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

In normal color mode, the rectangle retains its orange fill. In a black-and-white display workflow, it uses gray coloring because its mode is set to `Gray`. This lets you preserve a full-color slide while defining a distinct appearance for printing, previewing, or other workflows that honor the presentation's black-and-white display settings.

## **FAQ**

**Can I hide a shape only in black-and-white view?**

Yes. Choose `Hidden` for that shape. It stays visible in color view.

**Does this setting select the conversion algorithm for a monochrome TIFF?**

No. Choose the conversion algorithm when you [export the presentation to TIFF](/slides/nodejs-java/convert-powerpoint-to-tiff/).
