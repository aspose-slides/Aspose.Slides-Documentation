---
title: Export PowerPoint Shapes to SVG in JavaScript
linktitle: Shape Export to SVG
type: docs
weight: 20
url: /nodejs-java/export-shape-to-svg/
keywords:
- export shape
- shape to SVG
- SVG image
- vector graphics
- PowerPoint
- OpenDocument
- Node.js
- JavaScript
- Aspose.Slides
description: "Export a single PowerPoint shape to an SVG file or stream with Aspose.Slides for Node.js via Java."
---

## **Overview**

To reuse a PowerPoint diagram or icon on a web page, you can export it as a separate SVG image with Aspose.Slides for Node.js via Java. Vector elements stay sharp as the image scales. If you need a fixed-size PNG or JPEG preview, [create a shape thumbnail](/slides/nodejs-java/create-shape-thumbnails/) instead.

## **Export a Shape to SVG**

The `writeAsSvg` method of [Shape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/) writes the shape's rendered content to a Java output stream. The result contains the shape, not the entire slide background or neighboring shapes.

The example opens `input.pptx`, selects the first shape in the collection returned by [getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getShapes) on slide 1, and calls `shape.writeAsSvg` to save it to `shape.svg`. If slide 1 has no shapes, the example prints a message and skips file creation.

```javascript
const asposeSlides = require("aspose.slides.via.java");
const java = require("java");

var presentation = new asposeSlides.Presentation("input.pptx");
try {
    var slide = presentation.getSlides().get_Item(0);

    if (slide.getShapes().size() === 0) {
        console.log("Slide 1 does not contain a shape to export.");
    } else {
        var shape = slide.getShapes().get_Item(0);
        var svgStream = null;
        try {
            svgStream = java.newInstanceSync("java.io.FileOutputStream", "shape.svg");
            shape.writeAsSvg(svgStream);
        } catch (error) {
            console.log("The SVG file could not be written: " + error.message);
        } finally {
            if (svgStream !== null) {
                svgStream.close();
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Keep the presentation open while rendering. The output depends on the shape's formatting and on resources such as fonts and images. If you need the whole composition, [export the whole slide to SVG](/slides/nodejs-java/render-a-slide-as-an-svg-image/). The caller owns the stream and must close it.

## **FAQ**

**How do I choose which shape to export?**

Index `0` selects the backmost shape on the slide. If the stacking order can change, [find the shape by name](/slides/nodejs-java/shape-management/#identify-and-find-shapes) before exporting it.

**Can I use the SVG without creating a file?**

Yes. Pass a [ByteArrayOutputStream](https://docs.oracle.com/javase/8/docs/api/java/io/ByteArrayOutputStream.html) to the same method. After export, call [toByteArray](https://docs.oracle.com/javase/8/docs/api/java/io/ByteArrayOutputStream.html#toByteArray--) to get the SVG data.
