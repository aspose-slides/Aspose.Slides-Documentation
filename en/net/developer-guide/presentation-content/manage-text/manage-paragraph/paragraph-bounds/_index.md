---
title: Get Paragraph Bounds from Presentations in .NET
linktitle: Paragraph Bounds
type: docs
weight: 40
url: /net/paragraph-bounds/
keywords:
- paragraph bounds
- paragraph coordinate
- paragraph size
- text frame
- PowerPoint
- OpenDocument
- presentation
- .NET
- C#
- Aspose.Slides
description: "Learn how to retrieve paragraph bounds in Aspose.Slides for .NET to optimize text positioning in PowerPoint presentations."
---

## **Overview**

This article explains how to get the bounds, size, and coordinates of paragraphs in Aspose.Slides. It shows how to retrieve a paragraph rectangle from an [ITextFrame](https://reference.aspose.com/slides/net/aspose.slides/itextframe/) by using [IParagraph.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getrect/), how to get paragraph coordinates inside a table cell text frame, and highlights important details such as measurement units, the effect of text wrapping on bounds, pixel conversion, and effective paragraph formatting values.

## **Get Rectangular Coordinates of a Paragraph**

For this example, use `Shapes.pptx` with a text box as the first shape on the first slide. Use [IParagraph.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getrect/) to get the bounding rectangle of a paragraph.

```csharp
using Aspose.Slides;

using var presentation = new Presentation("Shapes.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0 || slide.Shapes[0] is not IAutoShape shape || shape.TextFrame?.Paragraphs.Count is not > 0)
{
    System.Console.WriteLine("The first shape must contain a paragraph.");
    return;
}
var paragraph = shape.TextFrame.Paragraphs[0];
var rectangle = paragraph.GetRect();
```

## **Get the Size of a Paragraph Inside a Table Cell TextFrame**

To get the size and coordinates of an [IParagraph](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/) in a table cell text frame, use [IParagraph.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getrect/). The returned rectangle is relative to the table cell text frame, so add the table position and cell offset when you need slide-level coordinates.

Use `source.pptx` with a table as the first shape on the first slide. The example draws a yellow rectangle around each nonempty paragraph in the second row and second column. Make sure this cell contains text.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("source.pptx");
var slide = presentation.Slides[0];

if (slide.Shapes.Count == 0 || slide.Shapes[0] is not ITable table || table.Rows.Count < 2 || table.Columns.Count < 2)
{
    System.Console.WriteLine("The first shape must be a table with at least two rows and two columns.");
    return;
}
var cell = table.Rows[1][1];

var cellX = table.X + cell.OffsetX;
var cellY = table.Y + cell.OffsetY;

foreach (var paragraph in cell.TextFrame.Paragraphs)
{
    if (string.IsNullOrEmpty(paragraph.Text))
        continue;

    var paragraphRectangle = paragraph.GetRect();
    var paragraphRectangleX = paragraphRectangle.X + (float)cellX;
    var paragraphRectangleY = paragraphRectangle.Y + (float)cellY;

    var paragraphBoundsShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, paragraphRectangleX, paragraphRectangleY, paragraphRectangle.Width, paragraphRectangle.Height);

    paragraphBoundsShape.FillFormat.FillType = FillType.NoFill;
    paragraphBoundsShape.LineFormat.FillFormat.SolidFillColor.Color = Color.Yellow;
    paragraphBoundsShape.LineFormat.FillFormat.FillType = FillType.Solid;
}

presentation.Save("output.pptx", SaveFormat.Pptx);
```


<!-- visual-explanation:paragraph-bounds:start -->
[![The slide origin leads to the table and cell origins. A wrapped paragraph rectangle is 241.5 points wide and 57.6 points high.](visual-paragraph-bounds-eca3cd91c283.svg)](visual-paragraph-bounds-eca3cd91c283.svg)

*Add the table position and cell offset to the cell-relative paragraph coordinates. The width and height stay the same.*
<!-- visual-explanation:paragraph-bounds:end -->

## **FAQ**

**How can I get the exact on-slide bounds of a specific paragraph?**

Use [IParagraph.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iparagraph/getrect/) to retrieve the paragraph's bounding rectangle. [IPortion.GetRect](https://reference.aspose.com/slides/net/aspose.slides/iportion/getrect/) provides the bounds of an individual portion.

**In what units are paragraph coordinates measured?**

They are measured in points, where 1 inch equals 72 points. This applies to all coordinates and dimensions on the slide.

**Does word wrapping affect a paragraph’s bounds?**

Yes. If [TextFrameFormat.WrapText](https://reference.aspose.com/slides/net/aspose.slides/textframeformat/wraptext/) is enabled for the [ITextFrame](https://reference.aspose.com/slides/net/aspose.slides/itextframe/), the text breaks to fit the area width, which changes the paragraph’s actual bounds.

**Can paragraph coordinates be reliably mapped to pixels in the exported image?**

Yes. Convert points to pixels using this formula: pixels = points × (DPI / 72). The result depends on the DPI chosen for rendering or export.

**How do I get the "effective" paragraph formatting parameters, taking style inheritance into account?**

Use the [effective paragraph formatting data structure](/slides/net/shape-effective-properties/); it returns the final consolidated values for indents, spacing, wrapping, RTL, and more.
