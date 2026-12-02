---
title: Přidání tvarů čar do prezentací v .NET
linktitle: Čára
type: docs
weight: 50
url: /cs/net/line/
aliases:
  - /cs/net/Line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- prostá čára
- konfigurovat čáru
- přizpůsobit čáru
- styl čáry
- hrot šipky
- PowerPoint
- prezentace
- .NET
- C#
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPointu v C# pomocí Aspose.Slides pro .NET. Přizpůsobte šířku čáry, vzory čárek, barvy a hroty šipek."
---
## **Přehled**

Aspose.Slides pro .NET vám umožňuje kreslit čáry na snímcích PowerPoint a formátovat je v C#. Níže uvedené příklady používají stejnou vodorovnou čáru k ukázce, jak je nastavena její pozice a délka a jak její tah a hroty šipek mění její vzhled.

## **Vytvoření prosté čáry**

Use [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) with [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) to draw a line on the first slide. The line starts 50 points from the left edge and 150 points from the top. A width of 300 points and a height of zero make it extend horizontally to the right.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Vytvoření čáry ve tvaru šipky**

Use [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) to style the line and set its endpoints independently. In this example, a short oval marks the left end and a long triangular arrowhead points to the right. The maroon stroke is 10 points wide, with a thick stripe between two thin stripes and a repeating dash‑dot pattern.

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

## **Porovnání šířek hrotu šipky**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) sets the thickness of the line in points. At each end, the arrowhead style determines the shape, the length sets its size along the line, and the width sets its size across the line. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) and [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) each take a predefined relative size from [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, or `Wide`. Select a visible arrowhead style at each end you want to format. With `None`, the width setting has no visible effect at that end.

This example draws four 6‑point lines with medium‑length triangular arrowheads. Only the arrowhead widths change. The last line combines a narrow starting arrowhead with a wide ending arrowhead.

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

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových hrotů šipek](arrowhead-widths.png)

## **FAQ**

**Jak mohu zajistit, aby čára zůstala připojena k objektům, když se pohybují?**

Use a [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) and [attach its endpoints to the shapes](/slides/cs/net/connector/). A plain line stays in place when the shapes move.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Read the [efektivní vlastnosti](/slides/cs/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) gives you the resolved stroke settings, and [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) gives you the resolved fill settings.

**Mohu zabránit uživatelům v přesunu nebo změně velikosti čáry?**

Yes. Use [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) to [zablokovat pohyb, změnu velikosti nebo obojí](/slides/cs/net/applying-protection-to-presentation/).