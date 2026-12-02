---
title: "Lägg till linjeformer i presentationer i .NET"
linktitle: "Linje"
type: docs
weight: 50
url: /sv/net/line/
aliases:
  - /sv/net/Line/
keywords:
- "linje"
- "skapa linje"
- "lägga till linje"
- "vanlig linje"
- "konfigurera linje"
- "anpassa linje"
- "streckstil"
- "pilspets"
- "PowerPoint"
- "presentation"
- ".NET"
- "C#"
- "Aspose.Slides"
description: "Lägg till horisontella linjer och pilar i PowerPoint‑bilder i C# med Aspose.Slides för .NET. Anpassa linjebredd, streckmönster, färger och pilspetsar."
---
## **Översikt**

Aspose.Slides for .NET låter dig rita linjer på PowerPoint‑bilder och formatera dem i C#. Exemplen nedan använder samma horisontella linje för att visa hur dess position och längd ställs in samt hur dess linjestil och pilspetsar ändrar dess utseende.

## **Skapa en enkel linje**

Använd [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) med [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) för att rita en linje på den första bilden. Linjen börjar 50 punkter från vänster kant och 150 punkter från toppen. En bredd på 300 punkter och en höjd på noll får den att sträcka sig horisontellt åt höger.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Skapa en pilformad linje**

Använd [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) för att formatera linjen och sätta dess ändpunkter oberoende av varandra. I detta exempel markerar en kort oval den vänstra änden och en lång triangulär pilspets pekar åt höger. Den kastanjefärgade linjen är 10 punkter bred, med ett tjockt streck mellan två tunna streck och ett upprepande dash‑dot‑mönster.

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

## **Jämför pilspetsens bredd**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) anger linjens tjocklek i punkter. Vid varje ände bestämmer pilspetsens stil formen, längden sätter dess storlek längs linjen och bredden sätter dess storlek tvärs över linjen. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) och [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) tar var för sig en fördefinierad relativ storlek från [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` eller `Wide`. Välj en synlig pilspetsstil vid varje ände du vill formatera. Med `None` har breddinställningen ingen synlig effekt vid den änden.

Detta exempel ritar fyra 6‑punkts linjer med medium‑långa triangulära pilspetsar. Endast pilspetsens bredd ändras. Den sista linjen kombinerar en smal startpilspets med en bred slutpilspets.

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

Från toppen till botten visar PowerPoint två smala pilspetsar, två medelstora pilspetsar, två breda pilspetsar och en smal vänsterpilspets ihopparad med en bred högerpilspets.

![Fyra horisontella linjer med lika tjocklek men olika start‑ och slutpilspetsbredd](arrowhead-widths.png)

## **FAQ**

**Hur kan jag få en linje att förbli fäst vid former när de flyttas?**

Använd en [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) och [attach its endpoints to the shapes](/slides/sv/net/connector/). En enkel linje förblir på plats när formerna flyttas.

**Hur kan jag läsa linjens format som PowerPoint visar när en linje ärver temainställningar?**

Läs de [effective properties](/slides/sv/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) ger dig de lösta linjestilsinställningarna, och [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) ger dig de lösta fyllnadsinställningarna.

**Kan jag förhindra att användare flyttar eller ändrar storlek på en linje?**

Ja. Använd [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) för att [lock movement, resizing, or both](/slides/sv/net/applying-protection-to-presentation/).