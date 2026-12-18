---
title: Get Paragraph Bounds from Presentations on Android
linktitle: Paragraph Bounds
type: docs
weight: 40
url: /androidjava/paragraph-bounds/
keywords:
- paragraph bounds
- paragraph coordinate
- paragraph size
- text frame
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Learn how to retrieve paragraph bounds in Aspose.Slides for Android via Java to optimize text positioning in PowerPoint presentations."
---

## **Overview**

This article explains how to get the bounds, size, and coordinates of paragraphs in Aspose.Slides. It shows how to retrieve a paragraph rectangle from an [ITextFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/) by using [IParagraph.getRect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraph/#getRect--), how to get paragraph coordinates inside a table cell text frame, and highlights important details such as measurement units, the effect of text wrapping on bounds, pixel conversion, and effective paragraph formatting values.

## **Get Rectangular Coordinates of a Paragraph**

For this example, use `Shapes.pptx` with a text box as the first shape on the first slide. Use [IParagraph.getRect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraph/#getRect--) to get the bounding rectangle of a paragraph.

```java
import com.aspose.slides.*;
import android.graphics.RectF;

Presentation presentation = new Presentation("Shapes.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    if (slide.getShapes().size() == 0 || !(slide.getShapes().get_Item(0) instanceof IAutoShape)) {
        System.out.println("The first shape must be a text shape.");
        return;
    }
    IAutoShape shape = (IAutoShape) slide.getShapes().get_Item(0);
    ITextFrame textFrame = shape.getTextFrame();
    if (textFrame == null || textFrame.getParagraphs().getCount() == 0) {
        System.out.println("The first shape must contain a paragraph.");
        return;
    }
    IParagraph paragraph = textFrame.getParagraphs().get_Item(0);
    RectF rectangle = paragraph.getRect();
} finally {
    presentation.dispose();
}
```

## **Get the Size of a Paragraph Inside a Table Cell TextFrame**

To get the size and coordinates of an [IParagraph](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraph/) in a table cell text frame, use [IParagraph.getRect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraph/#getRect--). The returned rectangle is relative to the table cell text frame, so add the table position and cell offset when you need slide-level coordinates.

Use `source.pptx` with a table as the first shape on the first slide. The example draws a yellow rectangle around each nonempty paragraph in the second row and second column. Make sure this cell contains text.

```java
import com.aspose.slides.*;
import android.graphics.RectF;
import android.graphics.Color;

Presentation presentation = new Presentation("source.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    if (slide.getShapes().size() == 0 || !(slide.getShapes().get_Item(0) instanceof ITable)) {
        System.out.println("The first shape must be a table.");
        return;
    }
    ITable table = (ITable) slide.getShapes().get_Item(0);
    if (table.getRows().size() < 2 || table.getColumns().size() < 2) {
        System.out.println("The table must have at least two rows and two columns.");
        return;
    }
    ICell cell = table.getRows().get_Item(1).get_Item(1);

    double cellX = table.getX() + cell.getOffsetX();
    double cellY = table.getY() + cell.getOffsetY();

    for (IParagraph paragraph : cell.getTextFrame().getParagraphs()) {
        if (paragraph.getText() == null || paragraph.getText().isEmpty()) {
            continue;
        }

        RectF bounds = paragraph.getRect();
        float slideX = bounds.left + (float) cellX;
        float slideY = bounds.top + (float) cellY;

        IAutoShape outline = slide.getShapes().addAutoShape(ShapeType.Rectangle, slideX, slideY, bounds.width(), bounds.height());

        outline.getFillFormat().setFillType(FillType.NoFill);
        outline.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.YELLOW);
        outline.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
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

Use [IParagraph.getRect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iparagraph/#getRect--) to retrieve the paragraph's bounding rectangle. [IPortion.getRect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iportion/#getRect--) provides the bounds of an individual portion.

**In what units are paragraph coordinates measured?**

They are measured in points, where 1 inch equals 72 points. This applies to all coordinates and dimensions on the slide.

**Does word wrapping affect a paragraph’s bounds?**

Yes. If you enable wrapping with [ITextFrameFormat.setWrapText](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframeformat/#setWrapText-byte-) for the [ITextFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/itextframe/), the text breaks to fit the area width, which changes the paragraph’s actual bounds.

**Can paragraph coordinates be reliably mapped to pixels in the exported image?**

Yes. Convert points to pixels using this formula: pixels = points × (DPI / 72). The result depends on the DPI chosen for rendering or export.

**How do I get the "effective" paragraph formatting parameters, taking style inheritance into account?**

Use the [effective paragraph formatting data structure](/slides/androidjava/shape-effective-properties/); it returns the final consolidated values for indents, spacing, wrapping, RTL, and more.
