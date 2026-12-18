---
title: Get Paragraph Bounds from Presentations in JavaScript
linktitle: Paragraph Bounds
type: docs
weight: 40
url: /nodejs-java/paragraph-bounds/
keywords:
- paragraph bounds
- paragraph coordinate
- paragraph size
- text frame
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Learn how to retrieve paragraph bounds in Aspose.Slides for Node.js via Java to optimize text positioning in PowerPoint presentations."
---

## **Overview**

This article explains how to get the bounds, size, and coordinates of paragraphs in Aspose.Slides. It shows how to retrieve a paragraph rectangle from a [TextFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/) by using [Paragraph.getRect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/paragraph/#getRect), how to get paragraph coordinates inside a table cell text frame, and highlights important details such as measurement units, the effect of text wrapping on bounds, pixel conversion, and effective paragraph formatting values.

## **Get Rectangular Coordinates of a Paragraph**

For this example, use `Shapes.pptx` with a text box as the first shape on the first slide. Use [Paragraph.getRect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/paragraph/#getRect) to get the bounding rectangle of a paragraph.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("Shapes.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    const shapes = slide.getShapes();
    if (shapes.size() === 0 || !java.instanceOf(shapes.get_Item(0), "com.aspose.slides.IAutoShape")) {
        console.log("The first shape must be a text shape.");
        return;
    }
    const textFrame = shapes.get_Item(0).getTextFrame();
    if (textFrame === null || textFrame.getParagraphs().getCount() === 0) {
        console.log("The first shape must contain a paragraph.");
        return;
    }
    const paragraph = textFrame.getParagraphs().get_Item(0);
    const rectangle = paragraph.getRect();
} finally {
    presentation.dispose();
}
```

## **Get the Size of a Paragraph Inside a Table Cell TextFrame**

To get the size and coordinates of a [Paragraph](https://reference.aspose.com/slides/nodejs-java/aspose.slides/paragraph/) in a table cell text frame, use [Paragraph.getRect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/paragraph/#getRect). The returned rectangle is relative to the table cell text frame, so add the table position and cell offset when you need slide-level coordinates.

Use `source.pptx` with a table as the first shape on the first slide. The example draws a yellow rectangle around each nonempty paragraph in the second row and second column. Make sure this cell contains text.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("source.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    const shapes = slide.getShapes();
    if (shapes.size() === 0 || !java.instanceOf(shapes.get_Item(0), "com.aspose.slides.ITable")) {
        console.log("The first shape must be a table.");
        return;
    }
    const table = shapes.get_Item(0);
    if (table.getRows().size() < 2 || table.getColumns().size() < 2) {
        console.log("The table must have at least two rows and two columns.");
        return;
    }
    const cell = table.getRows().get_Item(1).get_Item(1);

    const cellX = table.getX() + cell.getOffsetX();
    const cellY = table.getY() + cell.getOffsetY();
    const paragraphs = cell.getTextFrame().getParagraphs();

    for (let paragraphIndex = 0; paragraphIndex < paragraphs.getCount(); paragraphIndex++) {
        const paragraph = paragraphs.get_Item(paragraphIndex);
        if (!paragraph.getText()) {
            continue;
        }

        const bounds = paragraph.getRect();
        const slideX = java.newFloat(bounds.getX() + cellX);
        const slideY = java.newFloat(bounds.getY() + cellY);

        const outline = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, slideX, slideY, java.newFloat(bounds.getWidth()), java.newFloat(bounds.getHeight()));

        outline.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.NoFill));
        const lineFill = outline.getLineFormat().getFillFormat();
        const yellow = java.getStaticFieldValue("java.awt.Color", "YELLOW");
        lineFill.getSolidFillColor().setColor(yellow);
        lineFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    }

    presentation.save("output.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```


<!-- visual-explanation:paragraph-bounds:start -->
[![The slide origin leads to the table and cell origins. A wrapped paragraph rectangle is 241.5 points wide and 57.6 points high.](visual-paragraph-bounds-eca3cd91c283.svg)](visual-paragraph-bounds-eca3cd91c283.svg)

*Add the table position and cell offset to the cell-relative paragraph coordinates. The width and height stay the same.*
<!-- visual-explanation:paragraph-bounds:end -->

## **FAQ**

**How can I get the exact on-slide bounds of a specific paragraph?**

Use [Paragraph.getRect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/paragraph/#getRect) to retrieve the paragraph's bounding rectangle. [Portion.getRect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/portion/#getRect) provides the bounds of an individual portion.

**In what units are paragraph coordinates measured?**

They are measured in points, where 1 inch equals 72 points. This applies to all coordinates and dimensions on the slide.

**Does word wrapping affect a paragraph’s bounds?**

Yes. If you enable wrapping with [TextFrameFormat.setWrapText](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframeformat/#setWrapText) for the [TextFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/textframe/), the text breaks to fit the area width, which changes the paragraph’s actual bounds.

**Can paragraph coordinates be reliably mapped to pixels in the exported image?**

Yes. Convert points to pixels using this formula: pixels = points × (DPI / 72). The result depends on the DPI chosen for rendering or export.

**How do I get the "effective" paragraph formatting parameters, taking style inheritance into account?**

Use the [effective paragraph formatting data structure](/slides/nodejs-java/shape-effective-properties/); it returns the final consolidated values for indents, spacing, wrapping, RTL, and more.
