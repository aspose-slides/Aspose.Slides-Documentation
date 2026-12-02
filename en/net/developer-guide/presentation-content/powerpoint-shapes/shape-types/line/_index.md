---
title: Add Line Shapes to Presentations in .NET
linktitle: Line
type: docs
weight: 50
url: /net/line/
keywords:
- line
- create line
- add line
- plain line
- configure line
- customize line
- dash style
- arrowhead
- PowerPoint
- presentation
- .NET
- C#
- Aspose.Slides
description: "Add horizontal lines and arrows to PowerPoint slides in C# with Aspose.Slides for .NET. Customize line width, dash patterns, colors, and arrowheads."
---

## **Overview**

Aspose.Slides for .NET lets you draw lines on PowerPoint slides and format them in C#. The examples below use the same horizontal line to show how its position and length are set and how its stroke and arrowheads change its appearance.

## **Create a Plain Line**

Use [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) with [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) to draw a line on the first slide. The line starts 50 points from the left edge and 150 points from the top. A width of 300 points and a height of zero make it extend horizontally to the right.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Create an Arrow-Shaped Line**

Use [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) to style the line and set its endpoints independently. In this example, a short oval marks the left end and a long triangular arrowhead points to the right. The maroon stroke is 10 points wide, with a thick stripe between two thin stripes and a repeating dash-dot pattern.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Compare Arrowhead Widths**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) sets the thickness of the line in points. At each end, the arrowhead style determines the shape, the length sets its size along the line, and the width sets its size across the line. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) and [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) each take a predefined relative size from [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, or `Wide`. Select a visible arrowhead style at each end you want to format. With `None`, the width setting has no visible effect at that end.

This example draws four 6-point lines with medium-length triangular arrowheads. Only the arrowhead widths change. The last line combines a narrow starting arrowhead with a wide ending arrowhead.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

From top to bottom, PowerPoint shows two narrow arrowheads, two medium arrowheads, two wide arrowheads, and a narrow left arrowhead paired with a wide right arrowhead.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **FAQ**

**How can I make a line stay attached to shapes when they move?**

Use a [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) and [attach its endpoints to the shapes](/slides/net/connector/). A plain line stays in place when the shapes move.

**How can I read the line formatting that PowerPoint displays when a line inherits theme settings?**

Read the [effective properties](/slides/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) gives you the resolved stroke settings, and [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) gives you the resolved fill settings.

**Can I prevent users from moving or resizing a line?**

Yes. Use [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) to [lock movement, resizing, or both](/slides/net/applying-protection-to-presentation/).
